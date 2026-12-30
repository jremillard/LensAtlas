# Objective lens, 2 elements, 120 mm, f/7.5

- lens: US6462874B1/table-10A
- source: US6462874B1
- example: Table 10A in text.md
- type: objective lens
- elements: 2
- surfaces: sphere, even asphere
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
diffractive surfaces". It has 2 elements and 3 aspheric surfaces. The focal length is 120 mm at
f/7.5, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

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
| 2 | -16.511 | 45.839 | air | stop |
| 3 | -27.309 | 10 | 1.492 / 57.4 | element 2, asphere |
| 4 | -26.41 | 100 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.2404E-05 | -6.1378E-08 | -6.1124E-10 | 7.9732E-12 | -1.2215E-13 | 8.5264E-16 |
| 3 | 0 | 1.1624E-05 | 1.5139E-08 | 1.7689E-11 | -2.1022E-13 | 8.4427E-16 | -1.1446E-18 |
| 4 | 0 | 5.9418E-06 | 2.6785E-08 | -4.2053E-11 | 1.5765E-15 | 2.5137E-16 | -3.0608E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 120 | mm | 0.48 | printed | Table 10A in text.md |
| bf | paraxial focus from the last surface |  | 100 | mm | 0.8 | printed | Table 10A in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is printed as "100 mm" without decimals; the table gives 100.74 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
