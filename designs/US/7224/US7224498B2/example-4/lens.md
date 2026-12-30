# Zoom lens for document scanners, 8 elements, 37.338 to 53.27 mm, f/5.54 to 6.81

- lens: US7224498B2/example-4
- source: US7224498B2
- example: Numerical Example 4, in text.md
- type: zoom lens for document scanners
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 37.338 to 53.27
- f_number: 5.54 to 6.81
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for document scanners by Canon Kabushiki Kaisha from the patent "Image reading
apparatus". It has 8 elements and two aspheric surfaces. The focal length is 37.338 to 53.27 mm at
f/5.54 to 6.81. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | magnification | object distance | d4 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 37.338 | 5.54 | -0.189 | 209.21 | 21.412 | 10.047 | 17.7 |
| 2 | 53.27 | 6.81 | -0.321 | 209.253 | 2.847 | 5.802 | 40.475 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2410.96 | 2.23 | 1.834 / 37.2 | element 1 |
| 2 | 32.355 | 6.47 | air |  |
| 3 | 32.938 | 3.21 | 1.84666 / 23.8 | element 2 |
| 4 | 58.559 | d4 | air |  |
| 5 | 29.051 | 5.39 | 1.6968 / 55.5 | element 3 |
| 6 | -145.181 | 0.2 | air |  |
| 7 | 18.701 | 3.91 | 1.60311 / 60.6 | element 4 |
| 8 | 37.349 | 0.91 | air |  |
| 9 | -90.943 | 4.8 | 1.69895 / 30.1 | element 5 |
| 10 | 17.086 | 1.98 | air |  |
| 11 | infinity | 1.77 | air | stop |
| 12 | 25.356 | 4.61 | 1.48749 / 70.2 | element 6 |
| 13 | -41.637 | d13 | air |  |
| 14 | -68.143 | 6.23 | 1.58306 / 30.2 | element 7 |
| 15 | -38.232 | 3 | air | asphere |
| 16 | -14.005 | 4.7 | 1.49171 / 57.4 | element 8 |
| 17 | -32.658 | 0 | air | asphere |
| 18 | infinity | 0.7 | 1.51633 / 64.2 | cover glass of the sensor |
| 19 | infinity | d19 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 1.97457 | 4.64835E-06 | 8.16523E-09 | -2.36852E-10 |
| 17 | 0.339286 | -3.59117E-07 | -3.92157E-09 | 7.22697E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.338 | mm | 0.149 | printed | data of Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 53.27 | mm | 0.213 | printed | data of Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- It is a lens that reads a page: the page is near. The table prints the magnification of each
  position but not the distance to the page. The object distance and the last thickness d19 are
  calculated from the printed magnification.
- With them the way from the page to the sensor is 308.5 mm in both positions, as it must be in a
  scanner. That supports the table.
- The focal lengths and F-numbers are those for a far object.
- The text prints R14 as 68.143. The file has -68.143: with it both focal lengths fit (37.36 and
  53.28 mm; as printed they would be 27.1 and 33.2 mm), and the way from page to sensor is the same
  in both positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
