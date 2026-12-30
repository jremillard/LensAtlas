# Zoom lens, 7 elements, 26.779 to 95 mm, f/3.6 to 5.9

- lens: US6487024B2/example-4
- source: US6487024B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 26.779 to 95
- f_number: 3.6 to 5.9
- half_field_deg: 38 to 12.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and photographic device equipped
therewith". It has 7 elements and 1 aspheric surface. The focal length is 26.779 to 95 mm at f/3.6
to 5.9, with a half field of 38 to 12.75 degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | magnification | object distance | F-number | half field (deg) | d6 | d15 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | not given | infinity | 3.6 | 38 | 55.01104 | 0.17127 | 48.30112 |
| 2 | 50 | not given | infinity | not given | not given | 22.42483 | 7.73127 | 59.64112 |
| 3 | 95 | not given | infinity | 5.9 | 12.75 | 1.10904 | 23.93127 | 83.94112 |
| 4 | 27.964 | -0.03333 | 821.9663 | not given | not given | 57.8846 | 0.17127 | 48.30112 |
| 5 | 48.215 | -0.03333 | 1451.967 | not given | not given | 24.09149 | 7.73127 | 59.64113 |
| 6 | 91.609 | -0.03333 | 2801.994 | not given | not given | 1.98622 | 23.93127 | 83.94114 |
| 7 | 26.779 | -0.07464 | 340.5122 | not given | not given | 61.44527 | 0.17127 | 48.30113 |
| 8 | 43.935 | -0.12424 | 354.4208 | not given | not given | 28.6367 | 7.73127 | 59.64115 |
| 9 | 74.474 | -0.24807 | 334.9202 | not given | not given | 7.63723 | 23.93127 | 83.94123 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.8173 | 2 | 1.796681 / 45.37 | element 1 |
| 2 | 25.2797 | 6 | air | asphere |
| 3 | 50.2674 | 2 | 1.796681 / 45.37 | element 2 |
| 4 | 29.6283 | 6.2 | air |  |
| 5 | 36.3441 | 5 | 1.805182 / 25.35 | element 3 |
| 6 | 89.3067 | d6 | air |  |
| 7 | 46.982 | 3.2 | 1.518601 / 69.98 | element 4 |
| 8 | -248.0916 | 0.1 | air |  |
| 9 | 22.6327 | 6 | 1.518601 / 69.98 | element 5 |
| 10 | -3792.613 | 2 | air |  |
| 11 | infinity | 2 | air | stop |
| 12 | -81.59 | 8.7 | 1.79504 / 28.56 | element 6 |
| 13 | 20.174 | 1.4 | air |  |
| 14 | 41.251 | 5 | 1.625882 / 35.7 | element 7 |
| 15 | -44.4464 | d15 | air |  |
| 16 | infinity | d16 | air | second, fixed stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.2889 | -2.6622E-06 | -9.7533E-10 | -3.7704E-12 | -4.2736E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Example 4, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 48.30112 | mm | 0.174 | printed | Example 4, in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Example 4, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 59.64112 | mm | 0.3 | printed | Example 4, in text.md |
| f_3 | focal length | position 3 | 95 | mm | 0.38 | printed | Example 4, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 83.94112 | mm | 0.57 | printed | Example 4, in text.md |
| bf_4 | paraxial image from the last surface | position 4 | 48.30112 | mm | 0.006 | printed | Example 4, in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.00016665 | printed | Example 4, in text.md |
| bf_5 | paraxial image from the last surface | position 5 | 59.64113 | mm | 0.006 | printed | Example 4, in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.00016665 | printed | Example 4, in text.md |
| bf_6 | paraxial image from the last surface | position 6 | 83.94114 | mm | 0.006 | printed | Example 4, in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.00016665 | printed | Example 4, in text.md |
| bf_7 | paraxial image from the last surface | position 7 | 48.30113 | mm | 0.006 | printed | Example 4, in text.md |
| m_7 | magnification | position 7 | -0.07464 |  | 0.0003732 | printed | Example 4, in text.md |
| bf_8 | paraxial image from the last surface | position 8 | 59.64115 | mm | 0.006 | printed | Example 4, in text.md |
| m_8 | magnification | position 8 | -0.12424 |  | 0.0006212 | printed | Example 4, in text.md |
| bf_9 | paraxial image from the last surface | position 9 | 83.94123 | mm | 0.006 | printed | Example 4, in text.md |
| m_9 | magnification | position 9 | -0.24807 |  | 0.00124035 | printed | Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the lens table and the table of the aspheric terms name surface 3 as the
  aspheric one. The terms are filed here at surface 2. With them there the picture on the axis is
  sharp to a few tenths of a millimetre at all three focal lengths; at surface 3 the marginal rays
  at 95 mm would miss the focus by more than 20 mm. In examples 1 and 2 surface 3 is the back of a
  thin plastic layer on the first lens, which this example does not have.
- The table was read by an AI from the text of the patent and traced before it was taken.
