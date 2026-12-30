# Endoscope objective, 3 elements, 0.842 mm, f/3.64

- lens: US7561351B2/numerical-data-2
- source: US7561351B2
- example: Numerical data 2, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.842
- f_number: 3.64
- half_field_deg: 85.665
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Imaging module for
endoscopes". It has 3 elements and one aspheric surface. The focal length is 0.842 mm at f/3.64,
with a half field of 85.665 degrees. The same module with another front part: wider field, nearer
object.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4407 | 0.389 | 1.51157 / 56 | element 1 |
| 2 | 2.6231 | 0.4174 | air |  |
| 3 | infinity | 0.389 | 1.51157 / 56 | element 2 |
| 4 | 0.9218 | 0.6533 | air |  |
| 5 | infinity | 0.1037 | air | stop |
| 6 | 3.4792 | 1.167 | 1.58874 / 30.49 | element 3 |
| 7 | -0.6693 | 1.5594 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | -2.4451 | -7.1662E-01 | 4.6697E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.842 | mm | 0.00337 | printed | Numerical data 2 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 12 mm | 1.5594 | mm | 0.05 | printed | Numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radius of surface 2 as 2.2631. With 2.6231 (two digits exchanged) the focal
  length is 0.842 mm and the image distance 1.560 mm, both as printed; with 2.2631 they are 0.819
  and 1.577 mm, and no other single number of the table gives both. The table has 2.6231.
- The patent marks surface 3 as the stop. That is the flat face of the second lens. The text puts
  the stop as far in front of the last lens as in the first module, which is surface 5, the only
  plane surface in air.
- The table was read by an AI from the text of the patent and traced before it was taken.
