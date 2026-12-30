# Near-infrared lens, 4 elements, 2.5 mm, f/2

- lens: US9864168B2/embodiment-12
- source: US9864168B2
- example: Embodiment 12, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- f_number: 2
- half_field_deg: 39.5
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 2.5 mm at f/2, with
a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.091 | air | stop |
| 2 | 1.607 | 0.55 | 1.534 / 49.9 | asphere |
| 3 | 30.068 | 0.186 | air | asphere |
| 4 | -12.787 | 0.3 | 1.612 / 23.3 | asphere |
| 5 | -33.168 | 0.345 | air | asphere |
| 6 | -1.002 | 0.453 | 1.612 / 23.3 | asphere |
| 7 | -0.658 | 0.08 | air | asphere |
| 8 | 1.844 | 0.462 | 1.534 / 49.9 | asphere |
| 9 | 0.72 | 0.501 | air | asphere |
| 10 | infinity | 0.5 | 1.5085 / 64.16 | plane plate |
| 11 | infinity | 0.298 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -7.16E-02 | 2.19E-01 | -1.5E+00 | 3.83E+00 | -5.47E+00 | 2.28E+00 | 0 |
| 3 | 0 | -1.9E-01 | -4.84E-01 | 3.7E-01 | -2.33E-01 | 0 | 0 | 0 |
| 4 | 0 | -3.15E-01 | -1.14E-01 | -1.78E+00 | 4.07E+00 | -1.95E+00 | 0 | 0 |
| 5 | 0 | -6.93E-02 | 7.66E-02 | -1.05E+00 | 2.2E+00 | -2.1E+00 | 8.74E-01 | 0 |
| 6 | 0 | 2.7E-01 | -7.99E-02 | 4.74E-01 | -1.33E+00 | 1.86E+00 | -7.59E-01 | 0 |
| 7 | -0.898 | 5.34E-01 | -1.27E+00 | 2.83E+00 | -4.12E+00 | 3.55E+00 | -1.2E+00 | 0 |
| 8 | 0 | -2.44E-01 | 9.75E-02 | -2.58E-02 | -3.57E-03 | 4.44E-03 | -8.67E-04 | 0 |
| 9 | -5.22 | -1.09E-01 | 7.43E-02 | -5.12E-02 | 2.54E-02 | -8.35E-03 | 1.56E-03 | -1.24E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.0375 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.5340 in place of 1.54,
  1.6120 in place of 1.63, 1.5085 in place of 1.5168. With them the printed focal length is met
  within about 1 % and the image is sharp.
- The table leaves out the index of the filter; that of the other embodiments (1.5168) is taken.
- The table was read by an AI from the text of the patent and traced before it was taken.
