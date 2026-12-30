# Tiny lens of a lens array for three-dimensional pictures, case 4, f/2.8

- lens: US6473238B1/case-4
- source: US6473238B1
- example: Case 4 in text.md
- type: lens of a lens array
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

One lens of a plastic sheet with thousands of equal lenses, which shows or records a picture that
looks three-dimensional from all sides. A simple sheet has one curved face for each lens. Here the
sheet has two parts with fluoropolymer between them, so that the small picture behind each lens is
sharp over a field of 20°.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent does not say to which wavelength the index belongs.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9 | 2.97 | 1.586 | front face |
| 2 | 2.97 | 0.107 | 1.37 | asphere |
| 3 | 6.6 | 5.44 | 1.586 | back face; the image lies in the plastic, asphere |

Materials are the refractive index. The plastic is polycarbonate. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.4859E-02 | 8.9832E-02 | 1.1457E-02 | -5.2E-02 |
| 3 | -11 | -5.2175E-02 | 4.9907E-02 | 4.105E-03 | -3E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in air, from the f-number and the printed aperture |  | 5.6 | mm | 0.112 | printed | f/#: 2.8 times the aperture of surface 1, Case 4, text.md |
| image_distance | paraxial distance of the image from surface 3 | object at 1000 mm | 5.44 | mm | 0.3808 | printed | thickness of surface 3 in Case 4, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance follows from the table within 0 %: 5.4661 by calculation for rays close to the
  axis, 5.44 printed. Traced over the aperture, the light comes together within a few micrometers,
  also away from the axis.
- Case 1 of the patent is left out: its image lies 10 % behind the printed plane and no single
  change explains it.
- The table was read by an AI from the text of the patent and traced before it was taken.
