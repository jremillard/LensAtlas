# Laser scanning lens, 5 elements, 1 mm, f/23.7

- lens: US4269478A/embodiment-2
- source: US4269478A
- example: Embodiment 2 in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 23.7
- wavelength_um: 0.6328
- reading: AI

## Description

A laser scanning lens by Olympus Optical Co., Ltd. from the patent "Constant-speed scanning lens
system". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/23.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 632.8 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.589.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.2037 | 0.0171 | 1.63612 / 55.4 | element 1 |
| 2 | -0.1573 | 0.0191 | air |  |
| 3 | -0.1479 | 0.0163 | 1.56459 / 42.8 | element 2 |
| 4 | 5.456 | 0.0138 | air |  |
| 5 | -6.1854 | 0.0298 | 1.61985 / 53.2 | element 3 |
| 6 | -0.509 | 0.0008 | air |  |
| 7 | -1.0001 | 0.042 | 1.61985 / 53.2 | element 4 |
| 8 | -0.3543 | 0.0008 | air |  |
| 9 | -0.9159 | 0.0393 | 1.61985 / 53.2 | element 5 |
| 10 | -0.3684 | 1.224409 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1.
- Misprint corrected: the radius of surface 8 is printed as -0.3453 in the description and as
  -0.3543 in claim 3. With the number of the claim the focal length is 0.9987, with the other one
  0.949.
- The table was read by an AI from the text of the patent and traced before it was taken.
