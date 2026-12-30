# Camera lens, 6 elements, 5.5 mm, f/2.8

- lens: US5999337A/embodiment-5
- source: US5999337A
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- f_number: 2.8
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens system for electronic
photography". It has 6 elements and 1 aspheric surface. The focal length is 5.5 mm at f/2.8, with a
half field of 33.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.348 | 1.2 | 1.6691 / 55.4 | element 1, asphere |
| 2 | 2.85 | 1.55 | air |  |
| 3 | 8.313 | 2.87 | 1.84666 / 23.8 | element 2 |
| 4 | 12.653 | 1.35 | air |  |
| 5 | infinity | 3.08 | air | stop |
| 6 | -16.615 | 3.72 | 1.741 / 52.7 | element 3 |
| 7 | -6.296 | 0.1 | air |  |
| 8 | 20.755 | 3.68 | 1.56384 / 60.7 | element 4 |
| 9 | -6.336 | 1.2 | 1.84666 / 23.8 | element 5 |
| 10 | -23.152 | 0.2 | air |  |
| 11 | 10.991 | 2.41 | 1.6968 / 55.5 | element 6 |
| 12 | 49.036 | 3.77 | air |  |
| 13 | infinity | 5 | 1.51633 / 64.1 | filter block |
| 14 | infinity | -0.004071144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.1561E-03 | 9.1825E-06 | 1.927E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.5 | mm | 0.022 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
