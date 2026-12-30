# Camera lens, 6 elements, 6 mm, f/2.8

- lens: US5774279A/example-2
- source: US5774279A
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konica Corporation from the patent "Retrofoucus photographic lens". It has 6
elements and 3 aspheric surfaces. The focal length is 6 mm at f/2.8, with a half field of 27.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.8 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.483 | 1.17 | 1.492 / 57 | element 1 |
| 2 | 3.221 | 3.5 | air | asphere |
| 3 | infinity | 1 | 1.492 / 57 | element 2 |
| 4 | infinity | 3.6 | air |  |
| 5 | 9.595 | 1.5 | 1.72916 / 54.7 | element 3 |
| 6 | -14.787 | 1 | air |  |
| 7 | 8.889 | 3 | 1.492 / 57 | element 4, asphere |
| 8 | -3.478 | 1.2 | 1.583 / 30 | element 5 |
| 9 | 108.53 | 1 | air | asphere |
| 10 | infinity | 2.8 | 1.51633 / 64.1 | element 6 |
| 11 | infinity | 3.228194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.42107 | 5.6774E-04 | 1.5518E-04 | -5.0419E-06 | -1.5842E-07 | 1.0388E-07 |
| 7 | -2.3348 | 1.5768E-03 | 7.9947E-05 | -3.3498E-05 | 5.2856E-06 | -2.4338E-07 |
| 9 | -8.0636 | 3.3642E-03 | 8.706E-05 | 7.3358E-07 | -2.8962E-07 | 2.4122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.024 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the low-pass filter is in front of the aperture stop and the stop in
  front of the first positive lens behind it. The place in this space is not printed.
- The diffraction low-pass filter is given as a plane plate; the text prints no grating.
- The table was read by an AI from the text of the patent and traced before it was taken.
