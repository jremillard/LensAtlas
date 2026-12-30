# Zoom lens, 2 elements, 28.949 to 49.036 mm, f/6.3 to 10.7

- lens: US5835281A/table-ii
- source: US5835281A
- example: Table II in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.949 to 49.036
- f_number: 6.3 to 10.7
- half_field_deg: 36.75 to 23.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 28.949 to 49.036 mm at f/6.3 to 10.7, with a
half field of 36.75 to 23.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 28.949 | 6.3 | 36.75 | 17.75 | 8.232 |
| 2 | 36.818 | 8 | 30.45 | 11.75 | 20.586 |
| 3 | 49.036 | 10.7 | 23.8 | 6.25 | 39.77 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.6119 | 2.5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -5.013 | d2 | air | asphere |
| 3 | -16.6158 | 2 | 1.53522 / 40.6 | element 2 |
| 4 | -132.279 | d4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.8727 | 7.4641E-05 | -1.2925E-04 | 1.906E-05 | -2.2388E-08 |
| 2 | 0.5102 | 3.0795E-04 | -1.0673E-04 | 1.2361E-05 | -5.7955E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.949 | mm | 0.116 | printed | Table II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.232 | mm | 0.173694 | printed | Table II in text.md |
| f_2 | focal length | position 2 | 36.818 | mm | 0.147 | printed | Table II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 20.586 | mm | 0.220908 | printed | Table II in text.md |
| f_3 | focal length | position 3 | 49.036 | mm | 0.196 | printed | Table II in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.77 | mm | 0.294216 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the aperture stop is immediately in front of the first lens. The text does not say at what
  distance, so surface 1 next to it is used.
- The patent calls the aspheric terms A2 to A5. They belong to the powers 4, 6, 8 and 10: with them
  the light from the axis meets in one point.
- Misprint corrected: the third aspheric term of surface 1 (A8 here) is +1.9060E-5, the patent text
  has -1.9060E-5. With the printed sign the light spreads over more than 2 mm on the axis, with the
  other sign the lens is sharp at all three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
