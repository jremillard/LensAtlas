# Copier lens, 8 elements, 99.989 mm, f/4.5

- lens: US4836664A/example-3
- source: US4836664A
- example: Example 3 in text.md
- type: copier lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 99.989
- f_number: 4.5
- half_field_deg: 19.3
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A copier lens by Ricoh Company, Ltd. from the patent "Lens system for a copier". It has 8 elements
with spherical surfaces only. The focal length is 99.989 mm at f/4.5, with a half field of 19.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 184.129 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.831 | 6.973 | 1.7433 / 49.2 | element 1 |
| 2 | -164.168 | 0.047 | air |  |
| 3 | -158.572 | 4.571 | 1.6134 / 44.3 | element 2 |
| 4 | 20.024 | 1.236 | air |  |
| 5 | 23.571 | 1.399 | 1.51009 / 63.4 | element 3 |
| 6 | 17.825 | 2.915 | 1.497 / 81.6 | element 4 |
| 7 | 41.459 | 0.979 | air |  |
| 8 | infinity | 0.979 | air | stop |
| 9 | -41.459 | 2.915 | 1.497 / 81.6 | element 5 |
| 10 | -17.825 | 1.399 | 1.51009 / 63.4 | element 6 |
| 11 | -23.571 | 1.236 | air |  |
| 12 | -20.024 | 4.571 | 1.6134 / 44.3 | element 7 |
| 13 | 158.572 | 0.047 | air |  |
| 14 | 164.168 | 6.973 | 1.7433 / 49.2 | element 8 |
| 15 | -31.831 | 184.12900 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.989 | mm | 0.4 | printed | Example 3 in text.md |
| m | magnification | paraxial | -1 |  | 0.004 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 13 is printed without a readable sign ("r13 -158.572"). The symmetry gives
  +158.572. With it the focal length is 99.989 mm, as printed.
- The object and image distances are not printed. They are calculated for the printed magnification
  1:1, and are equal because the lens is symmetric to the stop. The half field belongs to the
  printed object height of 70 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
