# Eyepiece, 4 elements, 1 mm

- lens: US4592636A/example-eyepiece
- source: US4592636A
- example: Numerical Example of the Eye-piece (Table 4) in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Canon for the viewfinder of a single lens reflex camera whose picture is turned
upright by two prisms. It has four elements in three groups. The focal length is 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.769 | air | stop |
| 2 | -1.401 | 0.048 | 1.85026 / 32.3 | element 1 |
| 3 | 1.0757 | 0.125 | 1.51633 / 64.1 | element 2 |
| 4 | -1.5412 | 0.007 | air |  |
| 5 | 1.8845 | 0.149 | 1.56873 / 63.1 | element 3 |
| 6 | -1.0272 | 0.007 | air |  |
| 7 | 1.279 | 0.101 | 1.6968 / 55.5 | element 4 |
| 8 | infinity | 1.055029 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Numerical Example of the Eye-piece (Table 4) in text.md |
| bf | paraxial focus from the last surface |  | 1.0549 | mm | 0.002 | printed | Table 4 (front principal point) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists the surfaces from the focusing screen to the eye. Here they run the other way,
  from the eye to the screen, with the light from infinity.
- The pupil of the eye is 0.769 behind the last lens and at most 0.29 wide (printed), for a focal
  length of 1.
- The table prints R4 = 1.8845, R6 = 1.0757 and D6 = 0.148 (numbers of the patent). With them the
  focal length is 1.047 and the third lens is negative, but the text says that three lenses are
  positive and only the fourth is negative. Two minus signs and one digit are misprinted: with R4 =
  -1.8845, R6 = -1.0757 and D6 = 0.048 the focal length is 1.0002 (printed: 1) and the principal
  points are 0.0549 in front of the first and 0.2916 in front of the last surface (printed: 0.0549
  and 0.2920). No other single digit together with signs gives these three numbers.
- The three examples of the patent use this eyepiece enlarged to focal lengths of 20.33, 21.90 and
  22.10 mm, behind prisms of index 1.7725 with a path of 20.45, 22.10 and 22.31 mm. The prisms are
  not part of this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
