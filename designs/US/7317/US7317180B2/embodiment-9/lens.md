# Endoscope objective, 1 element, 1 mm

- lens: US7317180B2/embodiment-9
- source: US7317180B2
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 54.994
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Imaging optical system and
endoscope provided with imaging optical system". It has 1 element and one conic surface. The focal
length is 1 mm, with a half field of 54.994 degrees. It is a single lens behind the spherical
viewing port of an endoscope and pictures things that touch the port.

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
- Half field: 54.994 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2115 | 1.997 | 1.58874 / 30.49 | viewing port |
| 2 | 5.2145 | 5.2145 | air |  |
| 3 | infinity | 0.0666 | air | stop |
| 4 | infinity | 0 | air |  |
| 5 | infinity | 1.3314 | 1.81078 / 40.88 | element 1 |
| 6 | -0.8077 | 0 | air | asphere |
| 7 | infinity | 1.1583 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -0.669 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 0 mm | 1.1583 | mm | 0.13 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the outside of the viewing port itself, a sphere with the radius 7.2115 mm (surface
  1). So the object distance is 0 and the object is curved. The printed image plane is a compromise
  for the whole field: at the axis the paraxial image lies a little away from it.
- The f-number is not given for each embodiment. The text asks for f/3.7 or faster.
- Table 1 prints the half field with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
