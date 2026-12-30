# Camera lens, 9 elements, 4.1 mm, f/2.5

- lens: US6130714A/embodiment-2-camera
- source: US6130714A
- example: TABLE 3 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.5
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kabushiki Kaisha from the patent "Branch image pickup and view
system". It has 9 elements with spherical surfaces only. The focal length is 4.1 mm at f/2.5, with a
half field of 30.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.335 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 9.757 | 0.44 | air |  |
| 3 | 11.554 | 3.1 | 1.60311 / 60.7 | element 2 |
| 4 | -66.121 | 0.7 | air |  |
| 5 | infinity | 0.8 | 1.83481 / 42.7 | element 3 |
| 6 | 4.806 | 1.69 | air |  |
| 7 | -25.898 | 0.8 | 1.6968 / 55.5 | element 4 |
| 8 | 7.983 | 0.1 | air |  |
| 9 | 7.247 | 1.7 | 1.84666 / 23.9 | element 5 |
| 10 | infinity | 10.03 | air |  |
| 11 | 5.953 | 1.3 | 1.7725 / 49.6 | element 6 |
| 12 | infinity | 1.23 | air |  |
| 13 | -7.328 | 0.8 | 1.78472 / 25.7 | element 7 |
| 14 | 7.328 | 0.31 | air |  |
| 15 | -170 | 1.3 | 1.72916 / 54.7 | element 8 |
| 16 | -7.672 | 0.1 | air |  |
| 17 | 13.219 | 1.5 | 1.72916 / 54.7 | element 9 |
| 18 | -10.101 | 1 | air |  |
| 19 | infinity | 5 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.4 | air |  |
| 21 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.0164 | printed | TABLE 3 in text.md |
| bf | paraxial focus from the last surface |  | 2 | mm | 0.01 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name it. Surface 1 would be useless for tracing the edge of the picture;
  with surface 12 the light passes and the picture is sharp.
- This is the way of the light to the picture sensor. The two flat blocks at the end are the beam
  splitter and the cover glass of the sensor.
- The beam splitter also sends light to the finder: see embodiment-2-finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
