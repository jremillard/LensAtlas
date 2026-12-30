# Camera lens, 1 elements, 30.5 mm, f/9.7

- lens: US5390049A/example-1
- source: US5390049A
- example: Example 1 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.5
- f_number: 9.7
- half_field_deg: 35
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
- Half field: 35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.297 | 1 | 1.492 / 57 | element 1, asphere |
| 2 | 3.803 | 1.2 | air | asphere |
| 3 | infinity | 26.2431 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.30612 | -3.0438E-04 | 1.2905E-03 | -4.8454E-04 | 9.8378E-05 | -4.6842E-06 |
| 2 | 2.43221 | -2.4609E-03 | 1.7419E-03 | -1.3013E-03 | 4.2301E-04 | -5.729E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.5 | mm | 0.122 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface | total length minus the printed thicknesses | 26.3 | mm | 0.11 | printed | example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed total length of 28.5 mm reaches from the first face to the image.
- The film is bent to a cylinder with its hollow side towards the lens. Example 10 of the text gives
  a radius of 110 mm; other radii from 80 to 300 mm are allowed.
- The printed table of the depths of the aspheric faces agrees with the coefficients.
- The table was read by an AI from the text of the patent and traced before it was taken.
