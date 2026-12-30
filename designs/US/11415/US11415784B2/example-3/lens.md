# Lens, 10 elements, 15.7346 mm, f/1.85

- lens: US11415784B2/example-3
- source: US11415784B2
- example: Example 3, in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 15.7346
- f_number: 1.85
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Fujifilm from the patent "Imagaing optical system, projection display device, and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 15.7346 mm at
f/1.85, with a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1299 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.3846 | 8.4675 | 1.5168 / 64.20 |  |
| 2 | 163.7895 | 0.2597 | air |  |
| 3 | 37.9386 | 7.9221 | 1.717 / 47.93 |  |
| 4 | 15.931 | 7.8442 | air |  |
| 5 | infinity | 2.4935 | 1.71299 / 53.87 |  |
| 6 | 18.2839 | 16.0779 | air |  |
| 7 | 44.2059 | 1 | 1.79952 / 42.22 |  |
| 8 | 13 | 6.8182 | 1.79952 / 42.24 |  |
| 9 | -106.5063 | 14.4675 | air |  |
| 10 | infinity | 5.7403 | air | stop |
| 11 | -147.6468 | 6.0779 | 1.52249 / 59.83 |  |
| 12 | -37.6592 | 0.2597 | air |  |
| 13 | 158.2462 | 7.7403 | 1.497 / 81.54 |  |
| 14 | -18.5325 | 2.1039 | 1.78472 / 25.68 |  |
| 15 | -45.2705 | 0.2597 | air |  |
| 16 | 37.0662 | 7.4805 | 1.71299 / 53.87 |  |
| 17 | -86.9481 | 2.2078 | 1.76182 / 26.52 |  |
| 18 | infinity | 5.1948 | air |  |
| 19 | infinity | 1.2987 | 1.51633 / 64.14 | plane plate |
| 20 | infinity | 19.4878 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7346 | mm | 0.0629 | printed | Table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length of 27.72 and back focus of 46.88 do not belong to this table. The table
  gives 15.73, and its image lies at the printed last distance of 19.4878 for the printed object
  distance of 1299. The picture is sharp over the whole field. The calculated focal length is used
  here.
- The table was read by an AI from the text of the patent and traced before it was taken.
