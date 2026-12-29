# Projection television lens with four lenses, f/1.0, f = 78.381 mm

- lens: US4755028A/table-5
- source: US4755028A
- example: Table V, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.381
- f_number: 1.0
- half_field_deg: 33.16
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 29.66 behind surface after, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2976.16 | 8 | 1.492 / 57.1 | asphere |
| 2 | -286.606 | 31.893 | air | asphere |
| 3 | 65.041 | 21 | 1.526 / 60 |  |
| 4 | -272.887 | 6.862 | air |  |
| 5 | 469.386 | 9 | 1.492 / 57.1 | asphere |
| 6 | -196.786 | 44.813 | air | asphere |
| 7 | -34.497 | 3.5 | 1.586 / 34 | asphere |
| 8 | -40.2 | 10 | 1.412 / 50 |  |
| 9 | infinity | -4.59929 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1 | -2.458E-06 | 1.186E-10 | 4.64E-13 | -2.345E-16 | 1.32E-19 | -3.477E-23 |
| 2 | 0 | -1.856E-06 | 5.516E-10 | -8.511E-15 | 1.615E-16 | -5.779E-20 | 3.687E-24 |
| 5 | 0 | 1.478E-06 | 8.869E-10 | 3.815E-13 | 9.523E-17 | -5.373E-20 | 5.055E-23 |
| 6 | -1 | 1.954E-06 | 1.817E-09 | -1.999E-13 | 3.49E-16 | 9.004E-20 | 1.181E-22 |
| 7 | 0.01 | -6.038E-06 | 9.754E-09 | -9.658E-12 | 6.578E-15 | -3.86E-18 | 1.441E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.381 | mm | 1.17 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant -1 stands in the table under the surfaces 1, 2 and 5 without a visible column.
  It is taken for surface 1. For the light on the axis it makes hardly a difference.
- Between the last lens and the tube is a cooling liquid with an index of about 1.41.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 78.88 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
