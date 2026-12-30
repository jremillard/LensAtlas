# Optical pickup with collimator and objective, 2 elements, set for a DVD

- lens: US6052355A/example-dvd
- source: US6052355A
- example: Table 1 in text.md
- type: optical pickup lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.3073
- wavelength_um: 0.635
- reading: AI

## Description

An optical pickup lens by Konica Corporation from the patent "Optical pickup apparatus and a
compensation element therefor". It has 2 elements and 3 aspheric surfaces. The focal length is
4.3073 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 635 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.382 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.0876.
- Field: not given in the text.
- Image plane: the last surface, the far side of the cover plate.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.51455 | beam splitter, drawn as a plate |
| 2 | infinity | 2 | air |  |
| 3 | infinity | 5 | 1.51455 | beam splitter, drawn as a plate |
| 4 | infinity | 3 | air |  |
| 5 | 146.262 | 1.7 | 1.5383 | element 1 |
| 6 | -13.471 | 6 | air | asphere |
| 7 | infinity | 2 | air | stop |
| 8 | 2.114 | 2.2 | 1.5383 | element 2, asphere |
| 9 | -7.963 | 1.757 | air | asphere |
| 10 | infinity | 0.6 | 1.58 | cover plate of the disc |
| 11 | infinity | 0 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A3 | A4 | A5 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|---|
| 6 | -0.70862 | 0 | 0 | 0 | 0 | 0 | 0 |
| 8 | -0.9777 | 6.3761E-04 | 3.6688E-04 | 8.3511E-03 | -3.7296E-03 | 4.6548E-04 | -4.3124E-05 |
| 9 | -25.642 | 1.3752E-03 | -4.111E-03 | 2.1176E-02 | -1.3885E-02 | 1.6668E-03 | -1.2187E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image of the light source from surface 9, through the cover plate |  | 2.357 | mm | 0.005 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the patent goes on with the way back from the disc to the detector (surfaces 11 to
  22). It is the same lens in reverse and is left out here.
- The light source is imaged 0.0003 mm from the far side of the cover plate and is sharp up to a
  numerical aperture of 0.60 within 0.003 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
