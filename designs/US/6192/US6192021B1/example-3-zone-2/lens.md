# Optical pickup lens, second zone for the laser disc, 1 element

- lens: US6192021B1/example-3-zone-2
- source: US6192021B1
- example: Example 3-zone-2 in text.md
- type: optical pickup lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.388
- wavelength_um: 0.78
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus". It has 1
elements and 2 aspheric surfaces. The focal length is 3.388 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 119.89 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.04.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.114 | 2.1996 | 1.5336 | element 1, asphere |
| 2 | -7.963 | 1.42 | air | asphere |
| 3 | infinity | 1.25 | 1.4862 | cover plate of the disc |
| 4 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 1 | -0.97633 | 5.8178E-04 | 3.8447E-04 | 8.3731E-03 | -3.7151E-03 | 4.6882E-04 | -4.301E-05 |
| 2 | -24.914 | 1.3775E-03 | -4.1269E-03 | 2.1236E-02 | -1.3895E-02 | 1.6631E-03 | -1.2138E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mag | magnification |  | -0.029 |  | 0.0003 | printed | Example 3 in text.md |
| image | image of the light source from surface 2, through the cover plate |  | 2.67 | mm | 0.008 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the shape of the second zone of the front, h from 1.512 mm to 1.747 mm, which is made for
  the laser disc. The rest of the front has the shape of example-1-dvd. FORMAT.md has no form for
  zones.
- The distance of the light source is not printed. It is the one that gives the printed
  magnification; the image then falls on the far side of the cover plate.
- The table was read by an AI from the text of the patent and traced before it was taken.
