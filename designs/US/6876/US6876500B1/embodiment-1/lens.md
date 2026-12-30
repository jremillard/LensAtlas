# Telephoto lens, 2 elements, 6.78 mm, f/5.6

- lens: US6876500B1/embodiment-1
- source: US6876500B1
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.78
- f_number: 5.6
- half_field_deg: 18.85
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Fujinon Corporation from the patent "Single focus telescopic lens". It has 2
elements and 4 aspheric surfaces. The focal length is 6.78 mm at f/5.6, with a half field of 18.85
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.1 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 18.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3694 | 1.2 | 1.50614 / 56.4 | element 1, asphere |
| 2 | 1.3388 | 0.6 | air | asphere |
| 3 | 3.3996 | 0.85 | 1.50614 / 56.4 | element 2, asphere |
| 4 | 5.1383 | 3.4 | air | asphere |
| 5 | infinity | 0.3 | 1.5168 / 64.2 | plate |
| 6 | infinity | 0.03452419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -3.6917 | 0 | 1.7133E-01 | 0 | -4.396E-02 | 0 | -5.0041E-04 | 0 | 5.0369E-03 |
| 2 | -2.4019 | 0 | 1.5806E-01 | 0 | 1.535E-01 | 0 | -4.4437E-02 | 0 | 1.6781E-02 |
| 3 | -6.0107 | -3.4199E-02 | 7.205E-02 | -1.1363E-01 | 4.9707E-02 | 6.4963E-02 | 1.6065E-03 | -2.0051E-02 | -3.9186E-03 |
| 4 | -14.104 | -6.1089E-02 | 1.4457E-01 | -1.7482E-01 | 4.7195E-02 | 4.6892E-02 | -1.6917E-02 | -7.1234E-03 | 3.7643E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.78 | mm | 0.06 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 6.832 mm, 0.8 % longer than the printed 6.78 mm. No single
  number explains it for certain. Light on the axis is sharp within 0.04 mm and falls just behind
  the cover glass, so the table is kept as printed.
- K: with the printed numbers minus 1 the light is sharp, as in embodiment 2; with the numbers
  themselves it is spread over 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
