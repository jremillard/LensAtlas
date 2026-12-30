# Near-infrared lens, 3 elements, 2.5631 mm, f/2.19

- lens: US9864168B2/embodiment-2
- source: US9864168B2
- example: Embodiment 2, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.5631
- f_number: 2.19
- half_field_deg: 36.1
- wavelength_um: 0.94
- reading: AI

## Description

A near-infrared lens by Genius Electronic Optical from the patent "Near-infrared lens for cameras in
mobile devices". It has 3 elements with 6 aspheric surfaces. The focal length is 2.5631 mm at
f/2.19, with a half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for the near infrared, calculated (see Notes). The Abbe number is the printed
  one, at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1275 | air | stop |
| 2 | 1.190429 | 0.51 | 1.6175 / 23.35202 | asphere |
| 3 | 11.50411 | 0.25357 | air | asphere |
| 4 | -1.25471 | 0.524634 | 1.6175 / 23.35202 | asphere |
| 5 | -1.50217 | 0.572298 | air | asphere |
| 6 | 1.274121 | 0.35 | 1.6175 / 23.35202 | asphere |
| 7 | 0.859237 | 0.36 | air | asphere |
| 8 | infinity | 0.21 | 1.5115 / 64.2 | plane plate |
| 9 | infinity | 0.3 | air |  |

Materials are index / Abbe number: the calculated index in the near infrared (see Notes) and the
printed Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -5.4E-02 | 2.94E-02 | -6.62E-01 | 1.39E+00 | -1.01E+01 | 3.76E+01 | -5.78E+01 |
| 3 | 0 | -2.05E-01 | -8.69E-01 | 1.55E+00 | -3.56E+00 | 1.05E+00 | 0 | 0 |
| 4 | 0 | -2.57E-01 | -1.43E+00 | 1.01E+01 | -2.97E+01 | 4.7E+01 | -3.53E+01 | 0 |
| 5 | 2.402905 | -1.52E-01 | 1.41E+00 | -2.79E+00 | 6.42E+00 | -5.4E+00 | 2.34E+00 | 0 |
| 6 | -0.62102 | -9.82E-01 | 9.59E-01 | -6.71E-01 | 2.46E-01 | -6.59E-03 | -1.21E-02 | 0 |
| 7 | -4.03413 | -5.11E-01 | 5.91E-01 | -5.08E-01 | 2.71E-01 | -8.23E-02 | 1.05E-02 | 1.79E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5631 | mm | 0.03845 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names wavelengths from about 900 nm, preferably 940 nm. The table prints indices at the
  d line, and with them neither the focal length nor the sharpness comes out. The lens is written
  with one set of indices for the near infrared that fits all embodiments: 1.6175 in place of
  1.639753, 1.5115 in place of 1.52. With them the printed focal length is met within about 1 % and
  the image is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
