# Camera lens, 10 elements, 100 mm, f/1

- lens: US4717245A/numerical-example-1
- source: US4717245A
- example: Numerical Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "High relative aperture Gauss type lens". It
has 10 elements and 2 aspheric surfaces. The focal length is 100 mm at f/1, with a half field of
22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.22 | 12.31 | 1.816 / 46.6 | element 1 |
| 2 | -4382.55 | 0.29 | air |  |
| 3 | infinity | 5.77 | 1.51742 / 52.4 | element 2, asphere |
| 4 | 71.72 | 16.73 | 1.816 / 46.6 | element 3 |
| 5 | 298.96 | 2.28 | air |  |
| 6 | 2797.06 | 5.1 | 1.51742 / 52.4 | element 4 |
| 7 | 51.87 | 17.88 | air |  |
| 8 | infinity | 17.88 | air | stop |
| 9 | -51.11 | 3.47 | 1.80518 / 25.4 | element 5 |
| 10 | 125 | 25.96 | 1.816 / 46.6 | element 6 |
| 11 | -71.44 | 3.94 | air |  |
| 12 | -59.32 | 4.81 | 1.80518 / 25.4 | element 7 |
| 13 | infinity | 0.29 | air | asphere |
| 14 | -428.25 | 14.42 | 1.883 / 40.8 | element 8 |
| 15 | -93.85 | 0.19 | air |  |
| 16 | 986.86 | 10.77 | 1.883 / 40.8 | element 9 |
| 17 | -190.57 | 0.96 | air |  |
| 18 | 142.39 | 8.94 | 1.55963 / 61.2 | element 10 |
| 19 | 961.53 | 75.07048 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.553E-03 | 9.829E-08 | 5.007E-11 | -1.916E-14 | 5.896E-18 |
| 13 | 0 | -4.326E-03 | -2.413E-08 | 6.084E-11 | -2.496E-14 | 4.423E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed with an infinite radius; their curvature is in the first term,
  A, of power 2.
- The image distance is not printed; the last thickness is the paraxial focus.
- The calculated focal length is 99.1 instead of 100; one number may be slightly misprinted. The
  image is as sharp as in the other two examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
