# Camera lens, 1 element, 5.7 mm, f/2.7

- lens: US6055105A/example-1
- source: US6055105A
- example: Example 1 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.7
- f_number: 2.7
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Matsushita Electric Industrial Co., Ltd. from the patent "Optical system with
grating element and imaging device using the same". It has one element and 2 aspheric surfaces. The
focal length is 5.7 mm at f/2.7, with a half field of 22.4 degrees.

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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.84 | 2.5 | 1.588066 / 62.35 | element 1, asphere |
| 2 | -2.84149 | 3.6 | air | diffractive, asphere |
| 3 | infinity | 1.8 | 1.51633 / 64.1 | plate |
| 4 | infinity | 1.478165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -1.49016E-02 | -2.09289E-03 |
| 2 | 0 | -1.15108E-04 | -2.56899E-04 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -0.0036388 | -0.00012647 | 2.3874E-05 | -3.7806E-06 | -4.2142E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.7 | mm | 0.03 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grating as a layer with the index 5877 and the Abbe number -3.45 between
  two nearly equal surfaces. Here it is one surface with the optical path that this layer gives. The
  printed radii differ only in the last digits, so the power of the grating is known only to one or
  two digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
