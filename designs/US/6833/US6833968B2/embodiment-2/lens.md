# Camera lens, 2 elements, 3.74 mm, f/2.8

- lens: US6833968B2/embodiment-2
- source: US6833968B2
- example: Embodiment 2, table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.74
- f_number: 2.8
- half_field_deg: 32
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
- Half field: 32 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -4.9982 | 1.3 | 1.53 / 56 | element 1, asphere |
| 3 | -1.6179 | 0 | air | asphere |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 0.15 | air |  |
| 6 | 2.0396 | 0.8 | 1.53 / 56 | element 2, asphere |
| 7 | 1.6019 | 0.963 | air | asphere |
| 8 | infinity | 1.05 | 1.52 | cover glass |
| 9 | infinity | 1.2159 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 20.88 | -2.7E-02 | -8.479E-03 | -1.668E-01 | 1.49E-01 |
| 3 | 0.1066 | -2.228E-02 | 7.325E-03 | -3.84E-03 | -1.272E-03 |
| 6 | 0.06279 | -3.664E-02 | 2.669E-03 | -3.176E-03 | 1.428E-03 |
| 7 | -0.2613 | 2.194E-02 | -7.339E-02 | 4.147E-02 | -8.256E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.74 | mm | 0.015 | printed | Embodiment 2, table 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.2159 | mm | 0.02244 | printed | Embodiment 2, table 2 in text.md |
| f_L1 | focal length of lens 1 |  | 3.98 | mm | 0.0159 | printed | description of embodiment 2 in text.md |
| f_L2 | focal length of lens 2 |  | -38.38 | mm | 0.154 | printed | description of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.3 mm corresponds to a half field of 32 degrees.
- The text of the table prints each radius one line too high: the stop has the radius of the first
  lens face, and the last flat face of the lens has none. Moved down by one line, the radii fit the
  drawing (two bent lenses, a second diaphragm between them) and give the printed focal length and
  image distance to the last digit.
- The second diaphragm is a thin plate, surfaces 4 and 5. It only stops stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
