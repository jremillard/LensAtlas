# Camera lens, 2 elements, 3.7 mm, f/2.9

- lens: US6055105A/example-6
- source: US6055105A
- example: Example 6 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.9
- half_field_deg: 32.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Matsushita Electric Industrial Co., Ltd. from the patent "Optical system with
grating element and imaging device using the same". It has 2 elements and 3 aspheric surfaces. The
focal length is 3.7 mm at f/2.9, with a half field of 32.8 degrees.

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
- Half field: 32.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.52538 / 56.66 | element 1, asphere |
| 2 | 2.762 | 3.7 | air |  |
| 3 | 2.4557 | 3.5 | 1.52538 / 56.66 | element 2, diffractive, asphere |
| 4 | -10.7377 | 1 | air | diffractive, asphere |
| 5 | infinity | 1.8 | 1.51633 / 64.1 | plate |
| 6 | infinity | 2.65415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.34875E-04 | 2.21302E-04 | -3.1051E-05 |
| 3 | -0.72351 | 2.87854E-03 | 7.61648E-04 | 0 |
| 4 | 0 | 1.9868E-02 | 9.63528E-04 | 2.10456E-03 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | 0 | -0.00035256 | 0.00038782 | 0 | 0 |
| 4 | -0.011976 | 0.0010973 | -0.0021864 | -4.2724E-09 | -3.3348E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.015 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front surface of the second lens has a layer of the same index too. Its two radii are equal,
  so it has no power and only a weak phase of higher order.
- The patent describes the grating as a layer with the index 5877 and the Abbe number -3.45 between
  two nearly equal surfaces. Here it is one surface with the optical path that this layer gives. The
  printed radii differ only in the last digits, so the power of the grating is known only to one or
  two digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Stop: the text does not name one. With the stop at the front of the second lens the light spots stay
  small up to 0.7 of the field; with the stop at surface 1 the rays of the field miss the second lens.
