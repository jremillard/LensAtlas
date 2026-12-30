# Light field camera optics of a microscope, second example

- lens: US11150454B2/example-2
- source: US11150454B2
- example: Second example, in text.md
- type: microscope system
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.54607
- reading: AI

## Description

The camera side of a light field microscope by Olympus Corporation, from the patent "Microscope
pupil relay optical system and microscope device". A tube lens and a relay picture the pupil of the
objective on an outside plane, where an element that changes the light can stand. A camera lens then
makes the image on an array of tiny lenses, and each of these throws a small picture of the pupil on
the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number. The patent works with
  546.07 nm.

## System

- Object at infinity.
- Stop: 125.77 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 13.5.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.7717 | 8 | 1.48749 / 70.24 |  |
| 2 | -46.7738 | 1.2 | 1.80100 / 34.97 |  |
| 3 | -139.3052 | 3.6367 | air |  |
| 4 | 66.2221 | 4.463 | 1.80100 / 34.97 |  |
| 5 | -66.2221 | 1.2 | 1.64450 / 40.82 |  |
| 6 | 38.0108 | 8.7 | air |  |
| 7 | infinity | 23 | 1.51633 / 64.14 |  |
| 8 | infinity | 40 | air |  |
| 9 | 41.0478 | 3 | 1.68893 / 31.08 |  |
| 10 | 23.9637 | 4.98 | air |  |
| 11 | 27.9811 | 9 | 1.49700 / 81.55 |  |
| 12 | -48.3897 | 3.44 | air |  |
| 13 | -59.7355 | 3 | 1.68893 / 31.08 |  |
| 14 | 59.7355 | 42.77 | air |  |
| 15 | 178.9415 | 4.5 | 1.80518 / 25.43 |  |
| 16 | -100.5222 | 84.42 | air |  |
| 17 | 15.7517 | 8.8 | 1.68893 / 31.08 |  |
| 18 | 12.2838 | 4.54 | air |  |
| 19 | -23.8413 | 7.9 | 1.80518 / 25.43 |  |
| 20 | 16.8959 | 5.24 | 1.49700 / 81.55 |  |
| 21 | -27.3464 | 0.22 | air |  |
| 22 | 22.8104 | 10 | 1.49700 / 81.55 |  |
| 23 | 39.629 | 18.18 | air |  |
| 24 | -110.4627 | 10 | 1.80518 / 25.43 |  |
| 25 | -38.4406 | 20 | air |  |
| 26 | infinity | 6.25 | 1.56384 / 60.67 | stop, image of the pupil of the objective |
| 27 | infinity | 11 | air |  |
| 28 | 35.0232 | 5.5 | 1.49700 / 81.55 |  |
| 29 | -64.8748 | 4.5 | air |  |
| 30 | -50.5176 | 2 | 1.80100 / 34.97 |  |
| 31 | infinity | 41.989 | air |  |
| 32 | 62.6438 | 3 | 1.80518 / 25.43 |  |
| 33 | -77.4269 | 8.3202 | air |  |
| 34 | -26.963 | 2 | 1.80100 / 34.97 |  |
| 35 | 40.795 | 38.5908 | air |  |
| 36 | 88.3639 | 2.8 | 1.80518 / 25.43 |  |
| 37 | 57.3177 | 4.3 | air |  |
| 38 | 121.5478 | 5 | 1.49700 / 81.55 |  |
| 39 | -35.0232 | 22.9 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | text |
| bf | paraxial focus from the last surface of the table |  | 22.9 | mm | 0.6 | printed | Second example, distance to the lens array |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the pupil of the objective as surface 1, so surface n here is surface n + 1
  there. The image of this pupil lies on surface 26.
- The image plane here is the front of the lens array. The patent goes on with one lens of the
  array, 0.045 mm wide: radius 0.5502, thickness 0.8, index 1.458, plane rear face, 0.6515 to the
  sensor. Its focal length is 1.2 mm.
- The patent prints focal lengths of 104.11 and 150.1 for the two groups of the pupil relay.
- The table was read by an AI from the text of the patent and traced before it was taken.
