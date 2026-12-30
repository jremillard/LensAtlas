# Camera lens, 7 elements, 4.24 mm, f/2.5

- lens: US6130714A/embodiment-1-camera
- source: US6130714A
- example: TABLE 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.5
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Asahi Kogaku Kabushiki Kaisha from the patent "Branch image pickup and view
system". It has 7 elements with spherical surfaces only. The focal length is 4.24 mm at f/2.5, with
a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 10. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22 | 2.2 | 1.78472 / 25.7 | element 1 |
| 2 | -167.733 | 0.1 | air |  |
| 3 | 15.328 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 5.731 | 3.89 | air |  |
| 5 | -6.787 | 1.5 | 1.6516 / 58.5 | element 3 |
| 6 | -56.816 | 11.55 | air |  |
| 7 | 11.004 | 1.3 | 1.755 / 52.3 | element 4 |
| 8 | -40.098 | 0.1 | air |  |
| 9 | 8.686 | 1.4 | 1.6968 / 55.5 | element 5 |
| 10 | -15.529 | 0.19 | air |  |
| 11 | -8.663 | 0.8 | 1.68893 / 31.1 | element 6 |
| 12 | 6.178 | 1.17 | air |  |
| 13 | 41.44 | 1.5 | 1.7725 / 49.6 | element 7 |
| 14 | -7.889 | 0.8 | air |  |
| 15 | infinity | 5.6 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.4 | air |  |
| 17 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 18 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE 1 in text.md |
| bf | paraxial focus from the last surface |  | 2 | mm | 0.01 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name it. Surface 1 would be useless for tracing the edge of the picture;
  with surface 10 the light passes and the picture is sharp.
- This is the way of the light to the picture sensor. The two flat blocks at the end are the beam
  splitter and the cover glass of the sensor.
- The beam splitter also sends light to the finder: see embodiment-1-finder.
- The table was read by an AI from the text of the patent and traced before it was taken.
