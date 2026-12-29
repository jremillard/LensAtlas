# Catadioptric telescope with 100 m focal length, F/80

- lens: US4768869A/table-1
- source: US4768869A
- example: Table I, FIG. 1A
- type: telescope, mirrors and lenses
- elements: 11
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100000.0
- f_number: 80
- wavelength_um: 0.54607
- reading: AI

## Description

From the patent "Catadioptric imaging system" by Lockheed. The complete telescope: two mirrors that
make a narrower parallel beam, five lenses that make a first image and four that enlarge it. Only
calcium fluoride and the glass Hoya LAC7 are used. The patent says that this pair brings light of
five colors in the visible and near infrared to one focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 23, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -3750 | -1757.8125 | mirror | primary mirror, paraboloid |
| 2 | conic | -234.375 | 1757.8125 | mirror | secondary mirror, paraboloid |
| 3 | sphere | infinity | 2638.5 | air | hole in the primary mirror |
| 4 | sphere | 406.054687 | 14.0625 | 1.43500/95.06 |  |
| 5 | sphere | -451.523438 | 2.285156 | air |  |
| 6 | sphere | -434.121094 | 7.792969 | 1.65426/58.15 |  |
| 7 | sphere | -5462.285156 | 600.878906 | air |  |
| 8 | sphere | 126.972656 | 12.480469 | 1.43500/95.06 |  |
| 9 | sphere | -270.820312 | 2.402344 | air |  |
| 10 | sphere | -504.375 | 7.03125 | 1.65426/58.15 |  |
| 11 | sphere | 534.609375 | 123.046875 | air |  |
| 12 | sphere | -60.410156 | 4.6875 | 1.65426/58.15 |  |
| 13 | sphere | -72.714844 | 161.5 | air |  |
| 14 | sphere | infinity | 35.9 | air | first image plane |
| 15 | sphere | 30.576 | 3.1122 | 1.65426/58.15 |  |
| 16 | sphere | 24.8794 | 9.1637 | air |  |
| 17 | sphere | 20.5751 | 3.89025 | 1.43500/95.06 |  |
| 18 | sphere | -51.76535 | 0.9646 | air |  |
| 19 | sphere | 88.1062 | 3.1122 | 1.65426/58.15 |  |
| 20 | sphere | 13.8957 | 1.1466 | air |  |
| 21 | sphere | 15.77485 | 3.89025 | 1.43500/95.06 |  |
| 22 | sphere | -55.3371 | 510.7644 | air |  |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number. 1.435 is calcium fluoride and 1.65426 is Hoya LAC7.

| surface | K |
|---|---|
| 1 | -1 |
| 2 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100000 | mm | 3000 | printed | Table I |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints all lengths as multiples of the focal length. They are multiplied by 100 m here,
  the size of the plots.
- Rounding: Table I prints many lengths of the lenses with only two digits. With them the second
  image is far off. Tables II and III print the same two lens groups with more digits. So the rows 4
  to 13 are taken from Table II and the rows 15 to 22 from Table III, enlarged to the same size
  (focal lengths 585.94 mm and 45.5 mm). The mirrors are from Table V, where the focal points of
  both paraboloids coincide exactly, as the text says. The other spaces are from Table I. Then the
  focal length is within 3 % of the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
