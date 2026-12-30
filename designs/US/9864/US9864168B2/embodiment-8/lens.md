# Near-infrared lens, 4 elements, 3.9999 mm, f/2.4

- lens: US9864168B2/embodiment-8
- source: US9864168B2
- example: Embodiment 8, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.9999
- f_number: 2.4
- half_field_deg: 5.3
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 3.9999 mm at f/2.4,
with a half field of 5.3 degrees.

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
- Half field: 5.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.317 | air | stop |
| 2 | 1.09 | 0.586 | 1.6175 / 23.35202 | asphere |
| 3 | -10.1 | 0.05 | air | asphere |
| 4 | 1.69 | 0.315 | 1.6175 / 23.35202 | asphere |
| 5 | 1.15 | 0.382 | air | asphere |
| 6 | 169 | 0.24 | 1.6175 / 23.35202 | asphere |
| 7 | 0.716 | 0.278 | air | asphere |
| 8 | -1.45 | 0.24 | 1.6175 / 23.35202 | asphere |
| 9 | 18.9 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.5085 / 64.16 | plane plate |
| 11 | infinity | 0.3 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.89E-03 | -3.24E-01 | 1.65E-01 |
| 3 | 0 | -1.82E-01 | 3.05E-01 | 0 |
| 4 | 0 | -4.29E-01 | 1.03E+00 | 0 |
| 5 | 0 | -6.64E-01 | 4.64E-01 | 0 |
| 6 | 0 | -2.18E+00 | 5.19E+00 | 0 |
| 7 | 0 | -3.57E+00 | 8.84E+00 | 0 |
| 8 | 0 | -6.9E+00 | -8.21E+00 | 0 |
| 9 | 0 | -4.59E+00 | 1.53E+01 | -2.65E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9999 | mm | 0.06 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753, 1.5085 in place of 1.5168. With them the printed focal length is met within about 1 %
  and the image is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
