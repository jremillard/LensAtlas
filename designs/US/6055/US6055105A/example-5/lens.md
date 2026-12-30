# Camera lens, 2 elements, 3.8 mm, f/2.7

- lens: US6055105A/example-5
- source: US6055105A
- example: Example 5 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.7
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Matsushita Electric Industrial Co., Ltd. from the patent "Optical system with
grating element and imaging device using the same". It has 2 elements and 3 aspheric surfaces. The
focal length is 3.8 mm at f/2.7, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 1.2 | 1.52538 / 56.66 | element 1, asphere |
| 2 | 2.762 | 3.9 | air |  |
| 3 | 2.96 | 3.5 | 1.52538 / 56.66 | element 2, asphere |
| 4 | -5.96588 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | plate |
| 6 | infinity | 2.62825 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -2.81919E-04 | 7.89784E-05 | -6.96177E-06 |
| 3 | -3.20434 | 1.29008E-02 | -1.86932E-04 | 0 |
| 4 | 0 | 1.27485E-02 | 8.73112E-04 | 2.92707E-04 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 4 | -0.0099055 | -0.0013839 | 5.9749E-05 | -1.2014E-07 | -3.0379E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grating as a layer with the index 5877 and the Abbe number -3.45 between
  two nearly equal surfaces. Here it is one surface with the optical path that this layer gives. The
  printed radii differ only in the last digits, so the power of the grating is known only to one or
  two digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text does not name one. With the stop at the front of the second lens the light spots stay
  small up to 0.7 of the field; with the stop at surface 1 the rays of the field miss the second lens.
