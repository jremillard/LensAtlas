# Tiny lens of a lens array for three-dimensional pictures, case 6, f/1.5

- lens: US6473238B1/case-6
- source: US6473238B1
- example: Case 6 in text.md
- type: lens of a lens array
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

One lens of a plastic sheet with thousands of equal lenses, which shows or records a picture that
looks three-dimensional from all sides. A simple sheet has one curved face for each lens. Here the
sheet has two parts with air between them, so that the small picture behind each lens is sharp over
a field of 51.2°.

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
- Half field: 25.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.08 | 0.08 | 1.586 | front face |
| 2 | 0.097 | 0.012 | air | asphere |
| 3 | 0.103 | 0.13 | 1.586 | back face; the image lies in the plastic |

Materials are the refractive index. The plastic is polycarbonate. The patent prints no Abbe numbers.

| surface | K |
|---|---|
| 2 | 3.37 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance | paraxial distance of the image from surface 3 |  | 0.13 | mm | 0.0091 | printed | thickness of surface 3 in Case 6, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance follows from the table within 5 %: 0.1360 by calculation for rays close to the
  axis, 0.13 printed. Traced over the aperture, the light comes together within a few micrometers,
  also away from the axis.
- Case 1 of the patent is left out: its image lies 10 % behind the printed plane and no single
  change explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
