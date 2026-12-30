# Dark-field condenser lens for a 5x objective

- lens: US6259557B1/example-1
- source: US6259557B1
- example: First numerical example, in text.md
- type: illumination lens
- elements: 1
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

The condenser of a dark-field illuminator for a reflected-light microscope, by Nikon. A ring of
parallel light comes down outside the objective. A ring-shaped lens with one aspheric surface bends
it onto the specimen from the side.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/50 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9 | 1.516/64.1 | ring-shaped in use, asphere |
| 2 | -70 | 22.52591 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | -1 | 2.941E-02 | 4.713E-06 | -1.162E-08 | -3.743E-11 | 3.776E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focal_length | focal length | paraxial | 27.5 | mm | 0.11 | printed | First numerical example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 1 has no radius of its own: its curvature comes from the term A2 = 0.02941, which is 1/(2
  x 17). The patent gives 17 mm as the radius at the vertex.
- The size of the ring is not in the text. The lit field on the specimen is 5 mm wide.
- The second example is left out: it prints a focal length of 20 mm, the table gives 24 to 25 mm,
  and no single misprint explains that. The third example is one parabolic mirror.
- The table was read by an AI from the text of the patent and traced before it was taken.
