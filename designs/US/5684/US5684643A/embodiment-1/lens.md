# Camera lens, 8 elements, 4.12 mm, f/0.75

- lens: US5684643A/embodiment-1
- source: US5684643A
- example: First Embodiment in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 0.75
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast wide-angle lens system".
It has 8 elements and 1 aspheric surface. The focal length is 4.12 mm at f/0.75, with a half field
of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.102 | 1.3 | 1.7432 / 49.3 | element 1 |
| 2 | 12.987 | 5.5 | air |  |
| 3 | -142.5 | 1.2 | 1.6968 / 55.5 | element 2 |
| 4 | 21.312 | 3.89 | air |  |
| 5 | 76.198 | 4.18 | 1.84666 / 23.8 | element 3 |
| 6 | -21.584 | 3.45 | air |  |
| 7 | 12.734 | 2.5 | 1.84666 / 23.8 | element 4 |
| 8 | 6.818 | 6.66 | air |  |
| 9 | infinity | 9.11 | air | stop |
| 10 | -106.721 | 4.03 | 1.788 / 47.4 | element 5 |
| 11 | -17.223 | 0.1 | air |  |
| 12 | 49.138 | 1.2 | 1.84666 / 23.8 | element 6 |
| 13 | 10.144 | 8.12 | 1.7725 / 49.6 | element 7 |
| 14 | -74.2 | 0.11 | air |  |
| 15 | 13.765 | 5.7 | 1.66625 / 55.2 | element 8, asphere |
| 16 | -51.786 | 3.7 | air |  |
| 17 | infinity | 5.7 | 1.49782 / 66.8 | cover plate |
| 18 | infinity | 0.0003502165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -3.913E-05 | -4.109E-07 | 4.183E-09 | -3.552E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 9 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
