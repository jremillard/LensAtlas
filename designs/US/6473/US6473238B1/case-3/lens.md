# Tiny lens of a lens array for three-dimensional pictures, case 3, f/1.9

- lens: US6473238B1/case-3
- source: US6473238B1
- example: Case 3 in text.md
- type: lens of a lens array
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

One lens of a plastic sheet with thousands of equal lenses, which shows or records a picture that
looks three-dimensional from all sides. A simple sheet has one curved face for each lens. Here the
sheet has two parts with fluoropolymer between them, so that the small picture behind each lens is
sharp over a field of 60°.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.104 | 0.104 | 1.586 | front face |
| 2 | 0.166537 | 0.0215 | 1.36 | asphere |
| 3 | 0.120077 | 0.15882 | 1.586 | back face; the image lies in the plastic, asphere |

Materials are the refractive index. The plastic is polycarbonate. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.025853 | -4.63382E+02 | 4.93597E+05 | -2.66712E+07 |
| 3 | -14.096864 | -5.54914E+02 | 1.34159E+05 | 7.37554E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air, from the f-number and the printed aperture |  | 0.1702 | mm | 0.0034 | printed | f/#: 1.9 times the aperture of surface 1, Case 3, text.md |
| image_distance | paraxial distance of the image from surface 3 |  | 0.15882 | mm | 0.0111 | printed | thickness of surface 3 in Case 3, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance follows from the table within 5 %: 0.1511 by calculation for rays close to the
  axis, 0.15882 printed. Traced over the aperture, the light comes together within a few
  micrometers, also away from the axis.
- In this case the patent prints the curvature V of surfaces 2 and 3 in place of the radius; the two
  numbers in front of it are then the thickness and the aperture. The radii here are 1/V.
- The line of surface 3 is printed with the thickness 1.5882 and the aperture 2.0000, the same
  numbers as in case 9, which is ten times larger. They are taken as 0.15882 and 0.2; only then does
  the image fall on the printed plane.
- Case 1 of the patent is left out: its image lies 10 % behind the printed plane and no single
  change explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
