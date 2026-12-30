# Camera lens, 2 elements, 3.718 mm, f/2.8

- lens: US6888686B2/embodiment-1
- source: US6888686B2
- example: Embodiment 1, table 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.718
- f_number: 2.8
- half_field_deg: 31.5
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
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1005 | 1 | 1.525 / 56 | element 1, asphere |
| 2 | 0.9969 | 0.18 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.12 | air |  |
| 5 | -1.5132 | 1 | 1.525 / 56 | element 2, asphere |
| 6 | -0.9973 | 1.3415 | air | asphere |
| 7 | infinity | 0.5 | 1.52 | filter |
| 8 | infinity | 1 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.2914 | -2.893E-02 | 4.143E-02 | -1.157E-02 | -2.254E-02 |
| 2 | 2.038 | -8.885E-02 | 3.046E-01 | 3.106E+00 | -8.533E+00 |
| 5 | 4.601 | 6.354E-02 | -9.808E-01 | 7.594E-01 | 1.325E+00 |
| 6 | 0.1829 | -1.055E-02 | 8.696E-02 | -1.55E-01 | 8.639E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.718 | mm | 0.0149 | printed | Embodiment 1, table 1 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.022308 | printed | Embodiment 1, table 1 in text.md |
| f_L1 | focal length of lens 1 |  | 8.68 | mm | 0.0347 | printed | description of embodiment 1 in text.md |
| f_L2 | focal length of lens 2 |  | 3.34 | mm | 0.0134 | printed | description of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text says that the picture height of 2.24 mm corresponds to a half field of 31.5 degrees.
- The refractive index of the resins is printed with two decimals, 1.53 and 1.58. With 1.525 for the
  first (the value of the named resin Zeonex E48R) the printed focal length and image distance of
  embodiments 1 to 4 fit to the last digit; with 1.53 the focal lengths are 1 percent too short. So
  1.525 is used here.
- The stop is a thin plate with two faces, surfaces 3 and 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
