# Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.41

- lens: US6751029B2/example-2
- source: US6751029B2
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.85 to 2.41
- half_field_deg: 25.15 to 2.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens image pickup apparatus". It has 13
elements and 3 aspheric surfaces. The focal length is 1 to 9.5 mm at f/1.85 to 2.41, with a half
field of 25.15 to 2.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 25.15 | 0.17 | 3.7 | 1.2 | 0.7 | 0.2514859 |
| 2 | 5.5084 | not given | not given | 2.81 | 1.06 | 0.61 | 1.29 | 0.2572872 |
| 3 | 9.5 | 2.41 | 2.85 | 3.31 | 0.56 | 1.13 | 0.77 | 0.2714801 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.222 | 0.32 | 1.84666 / 23.9 | element 1 |
| 2 | 4.969 | 1.79 | 1.696797 / 55.5 | element 2 |
| 3 | -70.432 | 0.05 | air |  |
| 4 | 4.232 | 0.9 | 1.696797 / 55.5 | element 3 |
| 5 | 10.787 | d5 | air |  |
| 6 | 9.382 | 0.19 | 1.882997 / 40.8 | element 4 |
| 7 | 1.216 | 0.59 | air |  |
| 8 | -1.6 | 0.19 | 1.751127 / 38.7 | element 5 |
| 9 | 1.484 | 0.68 | 1.84666 / 23.9 | element 6 |
| 10 | -5.975 | d10 | air |  |
| 11 | infinity | 0.35 | air | stop |
| 12 | 1.542 | 0.95 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -64.251 | 0.05 | air | asphere |
| 14 | 1.898 | 0.21 | 1.84666 / 23.9 | element 8 |
| 15 | 1.251 | d15 | air |  |
| 16 | 2.091 | 0.95 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.61 | 0.19 | 1.84666 / 23.9 | element 10 |
| 18 | -3.873 | d18 | air |  |
| 19 | infinity | 0.62 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.29 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.19 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -2.78551 | 7.96262E-02 | -9.26559E-03 | -7.3243E-03 | 9.95008E-03 | 0 |
| 13 | -25216.4 | 2.19111E-02 | -4.009E-03 | 1.60193E-02 | -3.52999E-05 | 0 |
| 16 | -13.7912 | 1.52088E-01 | -3.91705E-02 | -2.285E-01 | 3.94277E-01 | -1.97608E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.4534). The
  spaces are printed with two digits only.
- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
