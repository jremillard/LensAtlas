# Camera lens, 7 elements, 1 mm, f/2

- lens: US4235520A/embodiment-4
- source: US4235520A
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle retrofocus lens system". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a half field of
32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.088 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.952 | 0.164 | 1.8044 / 39.62 | element 1 |
| 2 | 3.636 | 0.035 | air |  |
| 3 | 3.595 | 0.051 | 1.50137 / 56.4 | element 2 |
| 4 | 0.337 | 0.337 | air |  |
| 5 | 1.628 | 0.233 | 1.8061 / 40.95 | element 3 |
| 6 | -0.379 | 0.045 | 1.68893 / 31.08 | element 4 |
| 7 | 17.001 | 0.176 | air |  |
| 8 | -1.245 | 0.163 | 1.7847 / 26.22 | element 5 |
| 9 | 3.179 | 0.042 | air |  |
| 10 | -2.301 | 0.099 | 1.7432 / 49.41 | element 6 |
| 11 | -0.666 | 0.003 | air |  |
| 12 | 2.65 | 0.071 | 1.6935 / 53.23 | element 7 |
| 13 | -1.795 | 1.089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.089 | mm | 0.006 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -17.001 for the radius of surface 7, also in the claims. It is +17.001: with it
  the focal length is 1.002, the image distance 1.0906 and the focal length of the rear group 0.862
  (printed 1.0, 1.089 and 0.861). With the printed sign they are 0.956, 1.005 and 0.832. The other
  embodiments have a minus sign here.
- The printed focal length of the front group (-1.866) follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
