# Camera lens, 2 elements, 3.912 mm, f/2.8

- lens: US6833968B2/embodiment-3
- source: US6833968B2
- example: Embodiment 3, table 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.912
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Image pickup lens". The
stop stands in front. Behind it follow a plastic lens that is hollow towards the object, a second
diaphragm against stray light, a weak plastic lens and the cover glass of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.085 | air | stop |
| 2 | -10.1892 | 1.6 | 1.53 / 56 | element 1, asphere |
| 3 | -1.7455 | 0 | air | asphere |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 0.25 | air |  |
| 6 | 2.2687 | 0.78 | 1.53 / 56 | element 2, asphere |
| 7 | 1.5926 | 1.1306 | air | asphere |
| 8 | infinity | 1.05 | 1.52 | cover glass |
| 9 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 34.85 | -4.651E-02 | 2.14E-02 | -9.504E-02 | 5.164E-02 |
| 3 | -0.05254 | -1.206E-02 | 8.422E-03 | -3.085E-03 | -9.854E-04 |
| 6 | 0.1914 | -3.215E-02 | 7.814E-03 | -3.069E-03 | 1.297E-04 |
| 7 | -0.4005 | 7.101E-03 | -4.901E-02 | 3.515E-02 | -9.398E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.912 | mm | 0.0156 | printed | Embodiment 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.023472 | printed | Embodiment 3, table 3 in text.md |
| f_L1 | focal length of lens 1 |  | 3.73 | mm | 0.0149 | printed | description of embodiment 3 in text.md |
| f_L2 | focal length of lens 2 |  | -16.8 | mm | 0.0672 | printed | description of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.3 mm corresponds to a half field of 30 degrees.
- The text of the table prints each radius one line too high: the stop has the radius of the first
  lens face, and the last flat face of the lens has none. Moved down by one line, the radii fit the
  drawing (two bent lenses, a second diaphragm between them) and give the printed focal length and
  image distance to the last digit.
- The second diaphragm is a thin plate, surfaces 4 and 5. It only stops stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
