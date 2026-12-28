# Miniature camera lens, 6 elements, 4.05 mm, f/2

- lens: US10775592B2/embodiment-2
- source: US10775592B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2
- half_field_deg: 40.93
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.05 mm at f/2, with a half field of
40.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.93 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.162 | air | stop in the patent, stop |
| 2 | 2.291 | 0.234 | 2.0303 / 44.47 | 1 in the patent, element 1, asphere |
| 3 | 3.725 | 0.047 | air | 2 in the patent, asphere |
| 4 | 6.832 | 0.597 | 1.5294 / 30.07 | 3 in the patent, element 2, asphere |
| 5 | 19.545 | 0.039 | air | 4 in the patent, asphere |
| 6 | 6.265 | 0.222 | 1.6339 / 21 | 5 in the patent, element 3, asphere |
| 7 | 2.666 | 0.213 | air | 6 in the patent, asphere |
| 8 | 9.998 | 0.429 | 2.0691 / 69.01 | 7 in the patent, element 4, asphere |
| 9 | -21.105 | 0.545 | air | 8 in the patent, asphere |
| 10 | -3.06 | 0.464 | 1.569 / 56.18 | 9 in the patent, element 5, asphere |
| 11 | -5.654 | 0.341 | air | 10 in the patent, asphere |
| 12 | 1.804 | 0.915 | 1.5186 / 69.01 | 11 in the patent, element 6, asphere |
| 13 | 1.612686 | 0.468 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.461 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30697 | -2.2316426E-02 | -7.999664E-03 | -1.6208554E-02 | 1.3273273E-02 | -8.768999E-03 | 5.761436E-03 | -1.170638E-03 |
| 3 | 7.2969 | -3.1674434E-02 | -4.8347004E-02 | 3.265114E-02 | 3.102997E-03 | -1.397291E-02 | 3.911779E-03 | -1.525644E-03 |
| 4 | 10.427 | 4.5273862E-02 | -2.9455494E-02 | 1.0652185E-02 | 4.1595068E-02 | -3.0576584E-02 | -2.52163E-03 | 7.87359E-04 |
| 5 | -487.18 | -2.3727877E-02 | 2.0033645E-02 | -1.4516123E-01 | 6.920452E-02 | 1.453843E-02 | -1.2435101E-02 | 1.659874E-03 |
| 6 | 1.6033 | -1.1979612E-01 | -3.395455E-03 | -3.4699973E-02 | -3.047773E-02 | 8.8233154E-02 | -3.1730738E-02 | 1.141784E-03 |
| 7 | -10.128 | -2.6084314E-02 | 4.2716916E-02 | -1.2040576E-01 | 1.9776717E-01 | -1.3178815E-01 | 3.2006548E-02 | 5.68035E-04 |
| 8 | -486.64 | 4.120097E-03 | -1.7760363E-02 | 6.4611099E-02 | -5.5686018E-02 | -1.634841E-03 | 2.525535E-02 | -9.299127E-03 |
| 9 | -1611.1 | 2.091398E-03 | -7.4948812E-02 | 1.2559634E-01 | -9.7723428E-02 | 4.2376925E-02 | -6.801107E-03 | -3.34751E-04 |
| 10 | -88.734 | 1.4631972E-01 | -2.8671456E-01 | 3.9354218E-01 | -4.3985108E-01 | 3.0484721E-01 | -1.1615789E-01 | 1.7966162E-02 |
| 11 | -78.666 | -8.951524E-02 | 2.1097273E-01 | -2.6345929E-01 | 1.7415663E-01 | -6.5286901E-02 | 1.27E-02 | -9.81E-04 |
| 12 | -25.159 | -8.951524E-02 | 3.0926918E-02 | -3.107597E-03 | 7.33111E-05 | 4.62E-05 | 1.39E-06 | -1.34E-06 |
| 13 | -8.3363 | -1.3786239E-01 | 1.7202094E-02 | -2.716467E-03 | 1.80412E-04 | 2.46E-06 | -6.36E-07 | 4.38E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.93 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- The patent prints the same A4 for surfaces 11 and 12, as in 48 other lenses of this company. One
  of the two is probably a copying mistake, so rays far from the axis cannot be trusted.
