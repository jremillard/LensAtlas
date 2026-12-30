# Single plastic lens for a phone camera, F/2.8

- lens: US7092174B2/embodiment-2
- source: US7092174B2
- example: Embodiment 2
- type: miniature camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.23
- f_number: 2.8
- half_field_deg: 34.8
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
- Half field: 34.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | air | stop |
| 2 | -11.087 | 1.6 | 1.50920/56.5 | asphere |
| 3 | -1.5 | 3.382133 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -5.8E-02 | -2.8E-02 | -9E-03 | -7.5E-03 | -1.7E-02 |
| 3 | 0 | 9.2E-03 | 7E-04 | 1E-04 | 7E-05 | 5E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.23 | mm | 0.0129 | printed | table header |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The design is meant for an object at 500 mm. The printed focal length does not depend on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
