# Camera lens, 2 elements, 3.302 mm, f/2.8

- lens: US6888686B2/embodiment-3
- source: US6888686B2
- example: Embodiment 3, table 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.302
- f_number: 2.8
- half_field_deg: 35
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
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0546 | 1.1 | 1.525 / 56 | element 1, asphere |
| 2 | 1.1658 | 0.15 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.1 | air |  |
| 5 | -1.976 | 0.95 | 1.525 / 56 | element 2, asphere |
| 6 | -1.1538 | 0.4597 | air | asphere |
| 7 | infinity | 0.5 | 1.49 | filter |
| 8 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.1538 | -3.547E-03 | -1.102E-02 | 1.157E-02 | -1.312E-02 |
| 2 | 3.564 | -1.446E-01 | 6.199E-01 | -1.363E+00 | -2.819E+00 |
| 5 | 11.06 | -1.139E-01 | 5.364E-01 | -2.651E+00 | -2.241E+00 |
| 6 | 0.5836 | 5.789E-02 | -2.171E-01 | 3.016E-01 | -1.784E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.302 | mm | 0.0132 | printed | Embodiment 3, table 3 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.019812 | printed | Embodiment 3, table 3 in text.md |
| f_L1 | focal length of lens 1 |  | 4.78 | mm | 0.0191 | printed | description of embodiment 3 in text.md |
| f_L2 | focal length of lens 2 |  | 3.78 | mm | 0.0151 | printed | description of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.25 mm corresponds to a half field of 35 degrees.
- The refractive index of the resins is printed with two decimals, 1.53 and 1.58. With 1.525 for the
  first (the value of the named resin Zeonex E48R) the printed focal length and image distance of
  embodiments 1 to 4 fit to the last digit; with 1.53 the focal lengths are 1 percent too short. So
  1.525 is used here.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
