# Zoom lens, 13 elements, 1 to 9.5 mm, f/1.85 to 2.25

- lens: US6751029B2/example-3
- source: US6751029B2
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.5
- f_number: 1.85 to 2.25
- half_field_deg: 25.15 to 2.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens image pickup apparatus". It has 13
elements and 3 aspheric surfaces. The focal length is 1 to 9.5 mm at f/1.85 to 2.25, with a half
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
| 1 | 1 | 1.85 | 25.15 | 0.17 | 4 | 1.11 | 0.7 | 0.2540144 |
| 2 | 5.4768 | not given | not given | 3.06 | 1.11 | 0.6 | 1.21 | 0.2671262 |
| 3 | 9.5 | 2.25 | 2.85 | 3.61 | 0.56 | 1.11 | 0.7 | 0.2778962 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.58 | 0.37 | 1.84666 / 23.9 | element 1 |
| 2 | 5.42 | 1.95 | 1.696797 / 55.5 | element 2 |
| 3 | -57.296 | 0.05 | air |  |
| 4 | 4.421 | 0.95 | 1.696797 / 55.5 | element 3 |
| 5 | 10.702 | d5 | air |  |
| 6 | 9.879 | 0.19 | 1.882997 / 40.8 | element 4 |
| 7 | 1.265 | 0.65 | air |  |
| 8 | -1.638 | 0.19 | 1.757028 / 36.8 | element 5 |
| 9 | 1.51 | 0.73 | 1.84666 / 23.9 | element 6 |
| 10 | -4.811 | d10 | air |  |
| 11 | infinity | 0.35 | air | stop |
| 12 | 1.53 | 0.93 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -295.028 | 0.05 | air | asphere |
| 14 | 2.002 | 0.21 | 1.84666 / 23.9 | element 8 |
| 15 | 1.283 | d15 | air |  |
| 16 | 2.135 | 0.93 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.587 | 0.19 | 1.84666 / 23.9 | element 10 |
| 18 | -3.839 | d18 | air |  |
| 19 | infinity | 0.62 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.29 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.19 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -2.74811 | 8.27221E-02 | -1.26201E-02 | -2.76345E-03 | 9.55652E-03 | 0 |
| 13 | -2934.87 | 2.91161E-02 | -1.49451E-03 | -2.75977E-03 | 1.62846E-02 | 0 |
| 16 | -13.7806 | 1.44168E-01 | -3.92382E-02 | -2.11157E-01 | 3.79033E-01 | -1.97113E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 9.5 | mm | 0.038 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.4586). The
  spaces are printed with two digits only.
- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
