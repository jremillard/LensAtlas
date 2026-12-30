# Near-infrared lens, 4 elements, 3.7999 mm, f/2.3

- lens: US9864168B2/embodiment-6
- source: US9864168B2
- example: Embodiment 6, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.7999
- f_number: 2.3
- half_field_deg: 5.387
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 3.7999 mm at f/2.3,
with a half field of 5.387 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 100000000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.387 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.76 | 0.608 | 1.6175 / 23.35202 | asphere |
| 2 | 6.61 | 0.08 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 1.2 | 0.282 | 1.6175 / 23.35202 | asphere |
| 5 | 0.567 | 0.274 | air | asphere |
| 6 | -0.921 | 0.281 | 1.6175 / 23.35202 | asphere |
| 7 | 0.525 | 0.237 | air | asphere |
| 8 | -148 | 0.419 | 1.6175 / 23.35202 | asphere |
| 9 | -0.789 | 0.1 | air | asphere |
| 10 | infinity | 0.3 | 1.5085 / 64.16 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.332 | 1.88E-02 | -8.85E-02 | 2.99E-01 | -2.65E-01 |
| 2 | 0 | 8.43E-02 | -5.34E-02 | 3.59E-03 | 0 |
| 4 | 3.12 | 3.19E-01 | -8.4E-01 | 0 | 0 |
| 5 | 1.67 | 6.75E-01 | 4.41E+00 | 0 | 0 |
| 6 | 8.23 | 5.64E-01 | 0 | 0 | 0 |
| 7 | 0 | 8.28E-03 | -3.63E+00 | 2.6E+01 | 0 |
| 8 | 0 | -1.44E+00 | 2.44E-01 | 0 | 0 |
| 9 | 0 | -2.05E+00 | 6.47E+00 | -2.27E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7999 | mm | 0.057 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753, 1.5085 in place of 1.5168. With them the printed focal length is met within about 1 %
  and the image is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
