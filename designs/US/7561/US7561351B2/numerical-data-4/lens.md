# Endoscope objective, 2 elements, 0.972 mm, f/3.6

- lens: US7561351B2/numerical-data-4
- source: US7561351B2
- example: Numerical data 4, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.972
- f_number: 3.6
- half_field_deg: 65.87
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Imaging module for
endoscopes". It has 2 elements and one aspheric surface. The focal length is 0.972 mm at f/3.6, with
a half field of 65.87 degrees. The basic form set to a near object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.389 | 1.51157 / 56 | element 1 |
| 2 | 0.9218 | 0.4445 | air |  |
| 3 | infinity | 0.1037 | air | stop |
| 4 | 3.4792 | 1.167 | 1.58874 / 30.49 | element 2 |
| 5 | -0.6693 | 1.5675 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 5 | -2.4451 | -7.1662E-01 | 4.6697E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.972 | mm | 0.00389 | printed | Numerical data 4 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 15 mm | 1.5675 | mm | 0.05 | printed | Numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
