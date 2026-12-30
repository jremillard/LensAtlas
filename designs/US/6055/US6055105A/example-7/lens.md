# Camera lens, 2 elements, 3.8 mm, f/2.8

- lens: US6055105A/example-7
- source: US6055105A
- example: Example 7 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.8
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Matsushita Electric Industrial Co., Ltd. from the patent "Optical system with
grating element and imaging device using the same". It has 2 elements and 3 aspheric surfaces. The
focal length is 3.8 mm at f/2.8, with a half field of 31.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 1.2 | 1.52538 / 56.66 | element 1, asphere |
| 2 | 2.762 | 3.7 | air |  |
| 3 | 2.49966 | 3.5 | 1.52538 / 56.66 | element 2, asphere |
| 4 | -10.7377 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | plate |
| 6 | infinity | 2.400448 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.14602E-03 | 5.02799E-05 | -9.66224E-06 |
| 3 | 0.52478 | -4.23767E-03 | -2.5171E-03 | 0 |
| 4 | 0 | 1.9868E-02 | 9.63528E-04 | 2.10456E-03 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -0.014269 | 0.0022576 | -0.0023628 | -5.0903E-09 | -3.9732E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 3 is 2.49966, the patent text has 24.49966. With it the
  focal length is 3.797 (as printed it would be 65) and the axis is sharp.
- The patent describes the grating as a layer with the index 5877 and the Abbe number -3.45 between
  two nearly equal surfaces. Here it is one surface with the optical path that this layer gives. The
  printed radii differ only in the last digits, so the power of the grating is known only to one or
  two digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text does not name one. With the stop at the front of the second lens the light spots stay
  small up to 0.7 of the field; with the stop at surface 1 the rays of the field miss the second lens.
