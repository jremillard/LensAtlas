# Endoscope objective, 4 elements, 1 mm

- lens: US6181481B1/example-4
- source: US6181481B1
- example: Example 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, diffractive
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
endoscope". It has 4 elements with spherical surfaces and a diffractive one. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876. The number is the power of r. A negative C2 focuses. The patent prints the phase Φ = 2π φ
  / λ in radians, with the terms E, F, G, H and I. They were converted.

## System

- Object at infinity.
- Stop: surface 4.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2163 | 1.626 / 60.1 | element 1 |
| 2 | 0.4597 | 0.3786 | air |  |
| 3 | infinity | 0.4326 | 1.7997 / 25 | diffractive |
| 4 | infinity | 0.027 | air | stop |
| 5 | 3.1138 | 0.6976 | 1.5475 / 46.1 | element 2 |
| 6 | -0.8177 | 0.0768 | air |  |
| 7 | 20.8727 | 0.5678 | 1.6633 / 58.3 | element 3 |
| 8 | -0.6014 | 0.2163 | 1.7998 / 25 | element 4 |
| 9 | -1.9243 | 0.5138 | air |  |
| 10 | infinity | 2.5418 | 1.5163 / 64.1 |  |
| 11 | infinity | -0.11228 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 3 | 7.016016E-07 | 1.260268E-03 | 6.261314E-02 | 2.522968E+00 | -7.098687E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it lies on this surface.
- The sign of the diffractive terms follows from the text: a positive E gives a lens of negative
  power.
