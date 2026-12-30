# Near-infrared lens, 4 elements, 3.798 mm, f/2.2

- lens: US9864168B2/embodiment-7
- source: US9864168B2
- example: Embodiment 7, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.798
- f_number: 2.2
- half_field_deg: 5.469
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 4 elements with 8 aspheric surfaces. The focal length is 3.798 mm at f/2.2,
with a half field of 5.469 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.469 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.926 | 0.46 | 1.6175 / 23.35202 | asphere |
| 2 | -8.56 | 0.014829 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 1.87 | 0.300369 | 1.6175 / 23.35202 | asphere |
| 5 | 0.887 | 0.615285 | air | asphere |
| 6 | -0.751 | 0.2 | 1.6175 / 23.35202 | asphere |
| 7 | 0.606 | 0.281892 | air | asphere |
| 8 | 2.45 | 0.231201 | 1.6175 / 23.35202 | asphere |
| 9 | -1.12 | 0.1 | air | asphere |
| 10 | infinity | 0.3 | 1.5085 / 64.16 | plane plate |
| 11 | infinity | 0.1 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.00146 | -3.02E-02 | -2.91E-01 | 2.73E-01 | -3.98E-01 |
| 2 | 0 | 1.11E-01 | -3.06E-02 | 0 | 0 |
| 4 | 3.47 | 1.99E-02 | 3.78E-01 | 5.58E-03 | 0 |
| 5 | -0.91 | 3.01E-01 | 1.49E-01 | 0 | 0 |
| 6 | -28.5 | -3.34E+00 | -3.11E+00 | 0 | 0 |
| 7 | 0 | 6.75E+00 | -5.32E+01 | 0 | 0 |
| 8 | 0 | 1.34E+00 | 8.28E+00 | -1.6E+01 | 0 |
| 9 | 0 | -1.45E+00 | 1.48E+01 | 3.31E+00 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.798 | mm | 0.05697 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753, 1.5085 in place of 1.5168. With them the printed focal length is met within about 1 %
  and the image is sharp.
- The text gives 2.7018 mm from the first surface to the image, the table adds up to 2.624 mm.
- The rays meet about 0.15 mm behind the printed image plane and the image is less sharp (about
  0.015 mm) than in the other embodiments. A number in the table may be misprinted; no single change
  repairs it.
- The table was read by an AI from the text of the patent and traced before it was taken.
