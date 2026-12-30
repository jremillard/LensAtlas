# f-theta scanning lens, 100 mm, F/20, five lenses for 632.8 nm

- lens: US5018807A/example-4
- source: US5018807A
- example: Example 4, tables 7 and 8 in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 20
- wavelength_um: 0.6328
- reading: AI

## Description

A lens for laser printers and scanners, by Dainippon Screen. It turns the constant rotation of the
mirror into a spot that moves with constant speed. The last lens stands far behind the others, near
the picture. All lenses are single. From the patent "Lens system for optical beam scanner".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- F-number 20 (focal length divided by entrance pupil diameter).
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 10 | air | stop, scanning mirror |
| 2 | -36.4 | 1.55 | 1.77861 |  |
| 3 | -17.7 | 1.82 | air |  |
| 4 | -14.32 | 5 | 1.61655 |  |
| 5 | 160.77 | 2.16 | air |  |
| 6 | -586.93 | 5.11 | 1.77861 |  |
| 7 | -382.79 | 2.87 | air |  |
| 8 | -385.16 | 9.44 | 1.77861 |  |
| 9 | -31.13 | 121.82 | air |  |
| 10 | infinity | 13.4 | 1.51462 |  |
| 11 | -98.98 | 10.836 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.2 | printed | table 8 |
| f_lens2 | focal length of the second lens |  | -21.1 | mm | 0.1 | printed | text |
| f_lens5 | focal length of the fifth lens |  | 192.3 | mm | 0.5 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the indices are for the d line. But 1.77861, 1.61655 and 1.51462 fit common
  glasses (SF11, F2) at 632.8 nm, and the lens is made for this wavelength. They are taken as the
  indices at 632.8 nm.
- Radius 4 is printed as -160.77. With +160.77 the focal length is 100.0 mm and that of the second
  lens -21.1 mm, as printed. With the minus sign they are 89.5 and -25.8 mm. The plus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
