# Near-infrared lens, 4 elements, 2.4818 mm, f/2.199

- lens: US9864168B2/embodiment-3
- source: US9864168B2
- example: Embodiment 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.4818
- f_number: 2.199
- half_field_deg: 37.08
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 2.4818 mm at
f/2.199, with a half field of 37.08 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.08 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12476 | air | stop |
| 2 | 1.096272 | 0.489626 | 1.536 / 55.8 | asphere |
| 3 | 9.392786 | 0.114955 | air | asphere |
| 4 | -5.3966 | 0.24 | 1.536 / 55.8 | asphere |
| 5 | 30.94121 | 0.304479 | air | asphere |
| 6 | -1.19525 | 0.455357 | 1.536 / 55.8 | asphere |
| 7 | -0.6169 | 0.136123 | air | asphere |
| 8 | 2.878439 | 0.309657 | 1.536 / 55.8 | asphere |
| 9 | 0.713182 | 0.514822 | air | asphere |
| 10 | infinity | 0.21 | 1.5115 / 64.2 | plane plate |
| 11 | infinity | 0.3 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.49E-02 | 4.45E-01 | -2.53E+00 | 4.22E+00 | 2.12E-01 | -1.32E+01 | 0 |
| 3 | 0 | -2.57E-01 | -5.99E-01 | -3.33E+00 | 1.32E+01 | -2.25E+01 | 1.56E+01 | 0 |
| 4 | 0 | -2.48E-01 | -1.72E+00 | 2.75E+00 | -8.25E-01 | 3.75E+00 | 0 | 0 |
| 5 | 0 | 3.88E-02 | 4.13E-01 | -4.23E+00 | 1.92E+01 | -3.45E+01 | 2.64E+01 | 0 |
| 6 | 0 | 1.59E-01 | -5.61E-01 | 2.47E-01 | 1.68E+00 | -9.22E-01 | -2.76E+00 | 0 |
| 7 | -0.77041 | 8.59E-01 | -2.08E+00 | 4.19E+00 | -5.2E+00 | 5.27E+00 | -2.48E+00 | 0 |
| 8 | 3.352184 | -4.83E-01 | 1.39E-01 | 3.6E-01 | -5.23E-01 | 2.85E-01 | -5.68E-02 | 0 |
| 9 | -5.69912 | -3.51E-01 | 3.56E-01 | -2.96E-01 | 1.55E-01 | -4.56E-02 | 4.41E-03 | 4.71E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4818 | mm | 0.03723 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.5360 in place of
  1.5441, 1.5115 in place of 1.52. With them the printed focal length is met within about 1 % and
  the image is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
