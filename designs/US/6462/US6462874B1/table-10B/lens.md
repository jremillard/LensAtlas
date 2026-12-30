# Objective lens, 3 elements, 120 mm, f/7.5

- lens: US6462874B1/table-10B
- source: US6462874B1
- example: Table 10B in text.md
- type: objective lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 120
- f_number: 7.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

An objective lens by KSM Associates, Inc. from the patent "Optical systems employing stepped
diffractive surfaces". It has 3 elements and 3 aspheric surfaces. The focal length is 120 mm at
f/7.5, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.839 | 6.25 | 1.492 / 57.4 | element 1, asphere |
| 2 | -16.511 | 15.277 | air | stop |
| 3 | infinity | 7 | 1.492 / 57.4 | element 2 |
| 4 | 690.589 | 25.879 | air | diffractive |
| 5 | -27.309 | 10 | 1.492 / 57.4 | element 3, asphere |
| 6 | -26.41 | 100 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2404E-05 | -6.1378E-08 | -6.1124E-10 | 7.9732E-12 | -1.2215E-13 | 8.5264E-16 |
| 5 | 0 | 1.1624E-05 | 1.5139E-08 | 1.7689E-11 | -2.1022E-13 | 8.4427E-16 | -1.1446E-18 |
| 6 | 0 | 5.9418E-06 | 2.6785E-08 | -4.2053E-11 | 1.5765E-15 | 2.5137E-16 | -3.0608E-19 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 |
|---|---|---|
| 4 | -0.0003562177 | -1.867309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 120 | mm | 0.48 | printed | Table 10B in text.md |
| bf | paraxial focus from the last surface |  | 100 | mm | 0.8 | printed | Table 10B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 is a stepped diffractive surface: flat rings with steps of 1.195 micrometers, one wave
  of light each, whose edges lie on a sphere with the radius 690.589 mm. At 588 nm the steps have no
  power; the surface only corrects color. Here it is written as the sphere with a diffractive term
  that takes away its power at 588 nm. The terms were calculated from the sphere, they are not
  printed.
- The image distance is printed as "100 mm" without decimals; the table gives 100.73 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
