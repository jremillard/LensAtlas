# Zoom lens, 13 elements, 1 to 9.55 mm, f/1.85 to 2.34

- lens: US6751029B2/example-1
- source: US6751029B2
- example: Numerical Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.55
- f_number: 1.85 to 2.34
- half_field_deg: 25.15 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens image pickup apparatus". It has 13
elements and 3 aspheric surfaces. The focal length is 1 to 9.55 mm at f/1.85 to 2.34, with a half
field of 25.15 to 2.8 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.85 | 25.15 | 0.19 | 4.12 | 1.33 | 0.7 | 0.2556033 |
| 2 | 5.5934 | not given | not given | 3.17 | 1.14 | 0.63 | 1.4 | 0.2641255 |
| 3 | 9.55 | 2.34 | 2.8 | 3.73 | 0.58 | 1.06 | 0.97 | 0.2715242 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.319 | 0.37 | 1.84666 / 23.9 | element 1 |
| 2 | 5.514 | 1.92 | 1.696797 / 55.5 | element 2 |
| 3 | -50.721 | 0.06 | air |  |
| 4 | 4.615 | 0.91 | 1.696797 / 55.5 | element 3 |
| 5 | 11.76 | d5 | air |  |
| 6 | 9.938 | 0.19 | 1.882997 / 40.8 | element 4 |
| 7 | 1.363 | 0.64 | air |  |
| 8 | -1.784 | 0.19 | 1.743997 / 44.8 | element 5 |
| 9 | 1.675 | 0.79 | 1.84666 / 23.9 | element 6 |
| 10 | -8.099 | d10 | air |  |
| 11 | infinity | 0.35 | air | stop |
| 12 | 1.49 | 0.93 | 1.583126 / 59.4 | element 7, asphere |
| 13 | -79.68 | 0.05 | air | asphere |
| 14 | 2.15 | 0.21 | 1.84666 / 23.9 | element 8 |
| 15 | 1.317 | d15 | air |  |
| 16 | 2.181 | 0.91 | 1.583126 / 59.4 | element 9, asphere |
| 17 | -1.765 | 0.19 | 1.84666 / 23.9 | element 10 |
| 18 | -4.269 | d18 | air |  |
| 19 | infinity | 0.62 | 1.5168 / 64.2 | element 11 |
| 20 | infinity | 0.29 | 1.55232 / 63.4 | element 12 |
| 21 | infinity | 0.19 | 1.55671 / 58.6 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | -2.61343 | 8.32025E-02 | -1.74617E-02 | 9.65404E-03 | 6.65385E-03 | -3.59193E-04 |
| 13 | 1015.26 | 2.88979E-02 | 2.01318E-03 | 1.70037E-02 | -1.52363E-03 | 8.59177E-03 |
| 16 | -13.4586 | 1.31318E-01 | -3.34354E-02 | -2.12696E-01 | 3.85585E-01 | -2.06411E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 9.55 | mm | 0.0382 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.5014). The
  spaces are printed with two digits only.
- The patent gives all lengths with the shortest focal length as unit; they are entered as mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
