# Single plastic lens for a phone camera, F/2.8

- lens: US7092174B2/embodiment-1
- source: US7092174B2
- example: Embodiment 1
- type: miniature camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.8
- half_field_deg: 35.0
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for phones made of a single piece of plastic. The stop is in front, and both faces of
the lens are aspheric. The lens has feet that stand directly on the image sensor, so nothing has to
be adjusted. From Konica.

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
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -10.428 | 1.6 | 1.53000/55.5 | asphere |
| 3 | -1.539 | 3.377012 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.5945E-02 | -2.9068E-02 | -4.9889E-03 | -1.3894E-03 | -1.5322E-03 |
| 3 | 0 | 7.9636E-03 | 2.8364E-04 | 3.5119E-05 | 1.6103E-05 | 9.7463E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The design is meant for an object at 500 mm. The printed focal length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
