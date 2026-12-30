# Camera lens, 1 elements, 30 mm, f/9.7

- lens: US5390049A/example-8
- source: US5390049A
- example: Example 8 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30
- f_number: 9.7
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

The lens of a single-use camera by Konica, from the patent "Photographic lens". It is one thin
meniscus with the stop behind it, and both faces are aspheric. The film is bent to match the curved
picture that such a simple lens makes.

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
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.103 | 1.45 | 1.492 / 57 | element 1, asphere |
| 2 | 9.583 | 3.54 | air | asphere |
| 3 | infinity | 24.1393 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0010519 | -2.1384E-04 | -3.5992E-06 | -2.4606E-06 | -6.9894E-08 | -2.2113E-09 |
| 2 | -6.2895e-06 | -3.0058E-04 | -3.0842E-05 | -4.6406E-07 | -3.0668E-08 | -1.0879E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30 | mm | 0.12 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface | total length minus the printed thicknesses | 24.11 | mm | 0.11 | printed | example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length of 29.1 mm reaches from the first face to the image.
- The film is bent to a cylinder with its hollow side towards the lens. Example 10 of the text gives
  a radius of 110 mm; other radii from 80 to 300 mm are allowed.
- The printed table of the depths of the aspheric faces agrees with the coefficients.
- The table was read by an AI from the text of the patent and traced before it was taken.
