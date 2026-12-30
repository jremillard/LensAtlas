# Near-infrared lens, 4 elements, 3.9999 mm, f/2.8

- lens: US9864168B2/embodiment-9
- source: US9864168B2
- example: Embodiment 9, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.9999
- f_number: 2.8
- half_field_deg: 7
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 3.9999 mm at f/2.8,
with a half field of 7 degrees.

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
- Half field: 7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.279 | air | stop |
| 2 | 0.953 | 0.61 | 1.536 / 56.1 | asphere |
| 3 | -2.83 | 0.05 | air | asphere |
| 4 | 19.1 | 0.24 | 1.6175 / 23.35202 | asphere |
| 5 | 1.23 | 0.648 | air | asphere |
| 6 | 3.54 | 0.24 | 1.536 / 56.1 | asphere |
| 7 | 0.832 | 0.363 | air | asphere |
| 8 | -2.21 | 0.24 | 1.536 / 56.1 | asphere |
| 9 | -11.2 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.5085 / 64.16 | plane plate |
| 11 | infinity | 0.3 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.16E-02 | -5.23E-02 | -4.19E-01 |
| 3 | 0 | -1.14E-01 | 1.49E-01 | 0 |
| 4 | 0 | -4.18E-01 | 9.29E-01 | 0 |
| 5 | 0 | -1.8E-01 | 7.58E-01 | 0 |
| 6 | 0 | -4.42E-01 | -2.45E+00 | 0 |
| 7 | 0 | -8.9E-01 | -4.12E-01 | 0 |
| 8 | 0 | -3.81E+00 | 2.65E+00 | 0 |
| 9 | 0 | -3.48E+00 | 7.53E+00 | -9.47E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9999 | mm | 0.06 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.5360 in place of
  1.544102, 1.6175 in place of 1.639753, 1.5085 in place of 1.5168. With them the printed focal
  length is met within about 1 % and the image is sharp.
- The text gives 3.0414 mm from the first surface to the image, the table adds up to 3.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
