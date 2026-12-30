# Lens of an electronic camera with a finder branch, 4.27 mm, f/2.5, table 5

- lens: US6081374A/table-5
- source: US6081374A
- example: Embodiment 3, Table 5 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.5
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: AI

## Description

The camera path of a system by Asahi (Pentax). Behind the objective a block of glass splits the
light: this path goes on to the sensor and its lenses make the image smaller, the other path goes to
an optical finder. The last plates cover the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 1.3 | 1.66625 / 55.2 | element 1, asphere |
| 2 | 4.624 | 2.33 | air |  |
| 3 | 6.7 | 1.2 | 1.78472 / 25.7 | element 2 |
| 4 | 8.58 | 12.64 | air |  |
| 5 | 6.818 | 1.75 | 1.804 / 46.6 | element 3 |
| 6 | -117.78 | 0.2 | air |  |
| 7 | -13.7 | 0.8 | 1.68893 / 31.1 | element 4 |
| 8 | 6.08 | 0.26 | air |  |
| 9 | 11.166 | 1.7 | 1.7725 / 49.6 | element 5 |
| 10 | -11.166 | 0.8 | air |  |
| 11 | infinity | 5.6 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 0.99 | air |  |
| 13 | 11.306 | 2.17 | 1.72916 / 54.7 | element 7 |
| 14 | -11.306 | 0.08 | air |  |
| 15 | -9.68 | 0.8 | 1.84666 / 23.8 | element 8 |
| 16 | infinity | 0.7 | air |  |
| 17 | infinity | 1.2 | 1.51633 / 64.1 | element 9 |
| 18 | infinity | 1.37 | 1.49782 / 66.8 | element 10 |
| 19 | infinity | 0.1 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A8 |
|---|---|---|---|
| 1 | 0 | 4.91E-04 | -7.2E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | Embodiment 3, Table 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.2 | mm | 0.03 | printed | Embodiment 3, Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The block of glass behind the objective is the beam splitter; the last plates are the filters and
  the cover of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
