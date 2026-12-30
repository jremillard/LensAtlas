# Fisheye lens with prism, 0.75 mm, f/2.14

- lens: US9013544B2/example
- source: US9013544B2
- example: Specific example, in text.md
- type: fisheye lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.75
- f_number: 2.14
- half_field_deg: 95
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Ricoh for a camera that sees all around. Two such lenses stand back to back; each
sees 190 degrees. A right angle prism in the middle folds the light. The table has it unfolded, as a
glass block.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.1 | 1.2 | 1.834807 / 42.725324 | element 1 |
| 2 | 7.4 | 2.27 | air |  |
| 3 | -1809 | 0.8 | 1.531131 / 55.753858 | element 2, asphere |
| 4 | 4.58 | 2 | air | asphere |
| 5 | 17.1 | 0.7 | 1.639999 / 60.078127 | element 3 |
| 6 | 2.5 | 1.6 | air |  |
| 7 | infinity | 0.3 | air |  |
| 8 | infinity | 5 | 1.834000 / 37.160487 | prism |
| 9 | infinity | 1.92 | air |  |
| 10 | infinity | 0.15 | air | stop |
| 11 | 93.2 | 1.06 | 1.922860 / 18.896912 | element 4 |
| 12 | -6.56 | 1 | air |  |
| 13 | 3.37 | 1.86 | 1.754998 / 52.321434 | element 5 |
| 14 | -3 | 0.7 | 1.922860 / 18.896912 | element 6 |
| 15 | 3 | 0.3 | air |  |
| 16 | 2.7 | 1.97 | 1.531131 / 55.753858 | element 7, asphere |
| 17 | -2.19 | 0.8 | air | asphere |
| 18 | infinity | 0.4 | 1.516330 / 64.142022 | filter |
| 19 | infinity | 0 | air |  |
| 20 | infinity | 0.3 | 1.516330 / 64.142022 | filter |
| 21 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.612E-03 | -5.66534E-06 | -1.99066E-07 | 3.69959E-10 | 6.47915E-12 | 0 |
| 4 | 0 | -2.11E-03 | 1.66793E-04 | 9.34249E-06 | -4.44101E-07 | -2.96463E-10 | 0 |
| 16 | 0 | -6.934E-03 | -1.10559E-03 | 5.33603E-04 | -1.09372E-04 | 1.80753E-05 | -1.52252E-07 |
| 17 | 0 | 4.1954E-02 | -2.99841E-03 | -4.27219E-04 | 3.426519E-04 | -7.19338E-06 | -1.69417E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.75 | mm | 0.016 | printed | the text above the table |
| bf | paraxial image distance from the last surface |  | 0.3 | mm | 0.1 | printed | the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A12 of surface 16 is printed as "1.80753-5". It is read as 1.80753E-05.
- The image lies 0.075 mm in front of the printed place. All fields are sharp there.
- The focal length of the table is 0.7376 mm, the patent prints 0.75 mm: the patent prints it with
  two digits only.
- The table was read by an AI from the text of the patent and traced before it was taken.
