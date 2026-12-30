# Camera lens, 7 elements, 5.45 mm, f/2.8

- lens: US5999337A/embodiment-2
- source: US5999337A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 2.8
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens system for electronic
photography". It has 7 elements and 1 aspheric surface. The focal length is 5.45 mm at f/2.8, with a
half field of 33.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.075 | 1.2 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 4.483 | 1.35 | air |  |
| 3 | 7.5 | 1.1 | 1.69895 / 30.1 | element 2 |
| 4 | 3.894 | 2.18 | air |  |
| 5 | 11.798 | 2.1 | 1.84666 / 23.8 | element 3 |
| 6 | -168.59 | 2.13 | air |  |
| 7 | infinity | 3.21 | air | stop |
| 8 | -19.5 | 2.25 | 1.816 / 46.6 | element 4 |
| 9 | -6.892 | 0.12 | air |  |
| 10 | 23.37 | 3.16 | 1.60311 / 60.7 | element 5 |
| 11 | -5.249 | 1.2 | 1.84666 / 23.8 | element 6 |
| 12 | -34.871 | 0.1 | air |  |
| 13 | 11.592 | 1.89 | 1.804 / 46.6 | element 7 |
| 14 | 29.85 | 4.01 | air |  |
| 15 | infinity | 5 | 1.51633 / 64.1 | filter block |
| 16 | infinity | -0.001247653 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.9358E-04 | -4.9283E-07 | 2.4892E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
