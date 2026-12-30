# Endoscope objective, 1 element

- lens: US7317180B2/embodiment-7
- source: US7317180B2
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: 52.472
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Imaging optical system and
endoscope provided with imaging optical system". It has 1 element and one aspheric surface. It is a
single lens behind the spherical viewing port of an endoscope and pictures things that touch the
port.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 3.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: 52.472 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5649 | 1.2157 | 1.52765 / 56.25 | viewing port |
| 2 | 5.3492 | 5.3492 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | infinity | 0 | air |  |
| 5 | 10.4205 | 0.6357 | 1.70235 / 70 | element 1 |
| 6 | -0.7282 | 1.1481 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | 4.2107E-01 | -4.124E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image distance from the last surface of the table | object at 0 mm | 1.1481 | mm | 0.13 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the outside of the viewing port itself, a sphere with the radius 5.5649 mm (surface
  1). So the object distance is 0 and the object is curved. The printed image plane is a compromise
  for the whole field: at the axis the paraxial image lies a little away from it.
- The f-number is not given for each embodiment. The text asks for f/3.7 or faster.
- Table 1 prints the half field with a minus sign.
- Table 1 prints a focal length of 1.000 mm. The numbers of the table give 1.094 mm, but the image
  falls exactly on the printed image plane, so the printed focal length is taken as wrong.
- The table was read by an AI from the text of the patent and traced before it was taken.
