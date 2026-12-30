# Plastic telephoto lens for an instant camera, 3 elements, 114.3 mm, f/9.2

- lens: US4105308A/example-1
- source: US4105308A
- example: Example 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 114.3
- f_number: 9.2
- half_field_deg: 26.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Polaroid Corporation from the patent "Aspheric plastic triplet". It has 3 elements
and 2 aspheric surfaces. The focal length is 114.3 mm at f/9.2, with a half field of 26.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.86338 | 6.5532 | 1.49 / 57.2 | element 1 |
| 2 | 3184.2964 | 1.7018 | air | asphere |
| 3 | -145.39412 | 5.0292 | 1.59 / 30.8 | element 2 |
| 4 | 16.91759 | 5.2324 | air | asphere |
| 5 | 45.03075 | 1.2954 | 1.59 / 30.8 | element 3 |
| 6 | -112.97869 | 1.27 | air |  |
| 7 | infinity | 92.05654 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1 | 5.93627E-06 | -8.38722E-10 | -2.08289E-11 | 2.4179E-14 |
| 4 | -1 | 8.53173E-06 | 2.16075E-07 | -9.51837E-10 | -2.63674E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 114.3 | mm | 0.8 | printed | Example 1 in text.md |
| back_focus | paraxial focus from the stop (surface 7) |  | 90.17 | mm | 2 | printed | Example A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent is in inches. All lengths are multiplied by 25.4.
- The patent prints the two indices with two decimals only (acrylic 1.49, polystyrene 1.59), so the
  focal length comes out about 0.5 % longer than printed.
- The space behind element 1 is for a far object; the lens is focused with element 1.
- The stop, the shutter, is 0.05 inch behind the last surface; it is entered as surface 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
