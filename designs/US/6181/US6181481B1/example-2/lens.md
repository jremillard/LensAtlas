# Endoscope objective, 4 elements, 1 mm

- lens: US6181481B1/example-2
- source: US6181481B1
- example: Example 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens for
endoscope". It has 4 elements and 1 aspheric surface that is also diffractive. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876. The number is the power of r. A negative C2 focuses. The patent prints the phase Φ = 2π φ
  / λ in radians, with the terms E, F, G, H and I. They were converted.

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1981 | 1.7331 / 54.7 | element 1 |
| 2 | 0.6603 | 0.6501 | air | diffractive |
| 3 | infinity | 0.4817 | 1.5663 / 43.5 | element 2, stop |
| 4 | -0.8048 | 0.0495 | air |  |
| 5 | 10.722 | 0.764 | 1.7624 / 51.8 | element 3 |
| 6 | -0.523 | 0.1981 | 1.8 / 25 | element 4 |
| 7 | -2.2277 | 0.3714 | air |  |
| 8 | infinity | 1.9807 | 1.5163 / 64.1 |  |
| 9 | infinity | 0.118221 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 3.0323E-01 | 2.9034E+00 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | 4.446850E-05 | 1.018146E-02 | 8.523269E-01 | -7.043978E+00 | 3.661754E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it lies on this surface.
- The sign of the diffractive terms follows from the text: a positive E gives a lens of negative
  power.
