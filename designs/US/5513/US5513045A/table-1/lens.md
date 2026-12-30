# Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75

- lens: US5513045A/table-1
- source: US5513045A
- example: Table 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 0.75
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast aspherical lens system".
It has 8 elements and 1 aspheric surface. The focal length is 6.2 mm at f/0.75, with a half field of
34.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.829 | 1.49 | 1.7725 / 49.6 | element 1 |
| 2 | 14.335 | 4.91 | air |  |
| 3 | -112.034 | 1.29 | 1.51633 / 64.1 | element 2 |
| 4 | 21.403 | 2.16 | air |  |
| 5 | 155.159 | 4.49 | 1.84666 / 23.8 | element 3 |
| 6 | -24.296 | 0.1 | air |  |
| 7 | 13.937 | 3.74 | 1.84666 / 23.8 | element 4 |
| 8 | 8.225 | 17.52 | air |  |
| 9 | -75.16 | 6.36 | 1.7725 / 49.6 | element 5 |
| 10 | -18.342 | 0.1 | air |  |
| 11 | 52.875 | 1.49 | 1.84666 / 23.8 | element 6 |
| 12 | 12.314 | 9.11 | 1.7725 / 49.6 | element 7 |
| 13 | -78.843 | 0.1 | air |  |
| 14 | 14.223 | 6.36 | 1.6691 / 55.4 | element 8, asphere |
| 15 | 76.838 | 4.94 | air |  |
| 16 | infinity | 6 | 1.49782 / 66.8 | plate |
| 17 | infinity | 0.004179783 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -1.094E-05 | 1.2483E-07 | -1.9506E-09 | 9.7455E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.0248 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm in the long space between the front group (four lenses) and the rear
  group, surfaces 8 and 9, and does not print its distance.
- The aspheric coefficient A6 is printed as 0.12483e-7. Used here: 0.12483e-6, as US5602682A prints
  it for the same lens. With it the light on the axis is sharp; with the other value the edge ray
  misses by 0.33 mm.
- The image lies on the back of the last block (surface 17), a window or filter in front of the
  picture tube or sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
