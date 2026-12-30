# Camera lens, 2 elements, 3.792 mm, f/2.8

- lens: US6888686B2/embodiment-7
- source: US6888686B2
- example: Embodiment 7, table 7 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.792
- f_number: 2.8
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens by Milestone for phones and computers, from the patent "Lens for image pickup".
Two plastic lenses bent towards the stop between them, almost like a mirror image of each other, and
a filter in front of the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0807 | 1.1 | 1.583 / 30 | element 1, asphere |
| 2 | 1.2496 | 0.15 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.15 | air |  |
| 5 | -1.9498 | 0.95 | 1.583 / 30 | element 2, asphere |
| 6 | -1.6027 | 0.5091 | air | asphere |
| 7 | infinity | 0.5 | 1.49 | filter |
| 8 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1212 | -2.155E-02 | 3.33E-02 | -4.47E-02 | 1.366E-02 |
| 2 | 3.1 | -1.115E-01 | 7.037E-01 | -8.67E-01 | -1.43E+00 |
| 5 | 7.55 | -7E-02 | 2.77E-01 | -2.1E+00 | 2E+00 |
| 6 | 1.3 | 1.97E-02 | -1.6E-01 | 2.14E-01 | -1.25E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.792 | mm | 0.0152 | printed | Embodiment 7, table 7 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.022752 | printed | Embodiment 7, table 7 in text.md |
| f_L1 | focal length of lens 1 |  | 4.04 | mm | 0.0162 | printed | description of embodiment 7 in text.md |
| f_L2 | focal length of lens 2 |  | 7.69 | mm | 0.0308 | printed | description of embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.24 mm corresponds to a half field of 30.8 degrees.
- The refractive index of the resins is printed with two decimals, 1.53 and 1.58. With 1.525 for the
  first (the value of the named resin Zeonex E48R) the printed focal length and image distance of
  embodiments 1 to 4 fit to the last digit; with 1.53 the focal lengths are 1 percent too short. So
  1.525 is used here, and 1.583 in place of 1.58: this value, the usual one of polycarbonate, gives
  the printed focal length and image distance too.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
