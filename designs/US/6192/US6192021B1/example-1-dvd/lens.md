# Optical pickup lens, 1 element, 3.36 mm

- lens: US6192021B1/example-1-dvd
- source: US6192021B1
- example: Example 1 (tables 2 and 3) in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.36
- wavelength_um: 0.635
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus". It has 1
elements and 2 aspheric surfaces. The focal length is 3.36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 635 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.04.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.114 | 2.2 | 1.5383 | element 1, asphere |
| 2 | -7.963 | 1.76 | air | asphere |
| 3 | infinity | 0.6 | 1.58 | cover plate of the disc |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | -0.9777 | 6.3761E-04 | 3.6688E-04 | 8.3511E-03 | -3.7296E-03 | 4.6548E-04 | -4.3124E-05 |
| 2 | -24.914 | 1.3775E-03 | -4.1269E-03 | 2.1236E-02 | -1.3895E-02 | 1.6631E-03 | -1.2138E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | focus from surface 2, through the cover plate |  | 2.36 | mm | 0.006 | printed | Tables 2 and 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The front has three zones. This is the shape of the first (h below 1.401 mm) and the third zone (h
  above 1.566 mm), which serve the DVD. The second zone is a lens of its own here
  (example-1-zone-2). FORMAT.md has no form for zones.
- Examples 2 to 6 have the same first zone, back and cover plate; only the limits of the zones and
  the second zone differ.
- The table was read by an AI from the text of the patent and traced before it was taken.
