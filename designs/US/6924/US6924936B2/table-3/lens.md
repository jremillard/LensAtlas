# Laser projector relay with a scanning mirror and cylinder lenses and a linear Fresnel lens, f/4

- lens: US6924936B2/table-3
- source: US6924936B2
- example: embodiment 7, Table 3
- type: relay lens
- elements: 4
- surfaces: sphere, toroid, even asphere, mirror, tilted and decentered
- materials: glass names, model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: 4
- half_field_deg: not given
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

Part of a laser projector by Sony. A row of light spots (a grating light valve, 14 long) is imaged
at its own size by a relay of two mirrors with a common center, the Offner relay. A scanning mirror
in front of the image turns the row into a picture. The image of a turning mirror lies on a curved
surface, and cylinder lenses and a linear Fresnel lens make it flat.

## Conventions

- Lengths have an arbitrary unit in the patent; they are read as mm here. A radius is positive if
  its center of curvature is to the right (towards positive z).
- Thickness is the distance to the next surface along the z axis of the surface. The axes do not
  turn around at a mirror, so after a mirror the light can run against z.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z. A positive tilt about x turns the z axis
  towards -y, a positive tilt about y turns it towards +x. Its thickness follows the new z axis.
- The picture is scanned along y (X in the patent). The row of light spots lies along x (Y in the
  patent), at y = 50 and x = -7 to 7 in the object plane.
- The scanning mirror turns by the angle `scan` about x; `back` takes the turn away again for the
  axes behind it.
- Toroid: a cylinder, curved only along y.
- Asphere: z = c h² / (1 + sqrt(1 - (1+K) c² h²)) + sum of A_n h^n, with c = 1/radius and h = y.
- Fresnel surface: the surface is flat, and light is bent as if it had the slope of the curve at
  that height.

## System

- Object at a distance of 300 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.125.
- Field: object heights up to 50.5.
- Wavelengths: 0.5876 um. The main one is 0.5876 um.
- Image: surface 16, plane.

| position | scan | back |
|---|---|---|
| 1 | -2.25 | 2.25 |
| 2 | 0 | 0 |
| 3 | 2.25 | -2.25 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -300 | -147.908917 | mirror | primary mirror, first reflection |
| 2 | sphere | -150 | 147.908917 | mirror | secondary mirror, stop |
| 3 | sphere | -300 | -150 | mirror | primary mirror, second reflection |
| 4 | coordinate break |  | 0 |  | to the scanning mirror, middle of the scan |
| 5 | coordinate break |  | 0 |  | turn of the scanning mirror |
| 6 | sphere | infinity | 0 | mirror | surface 4, scanning mirror |
| 7 | coordinate break |  | 0 |  |  |
| 8 | coordinate break |  | 98.65 |  | to the axis of the reflected light |
| 9 | toroid | y: -271.041, x: infinity | 8 | BSC7 | surface 6 in the patent |
| 10 | toroid | y: -186, x: infinity | 34.31 | air | surface 7 in the patent |
| 11 | toroid | y: -109.37, x: infinity | 5 | BSC7 | surface 8 in the patent |
| 12 | sphere | infinity | 7.95 | air | surface 9 in the patent |
| 13 | toroid | y: -70.01, x: infinity | 3.5 | BSC7 | surface 10 in the patent |
| 14 | sphere | infinity | 1 | 1.49154 / 57.8 | surface 11 in the patent |
| 15 | toroid | y: -27.80837, x: infinity | 1.6 | air | Fresnel surface, surface 12 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are glass names of Hoya or index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | -0.51035 | 2.289700E-6 | 1.374700E-9 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 4 | 0 | -50 | 22 | 0 | 0 | decenter first |
| 5 | 0 | 0 | scan | 0 | 0 | decenter first |
| 7 | 0 | 0 | back | 0 | 0 | decenter first |
| 8 | 0 | 0 | 22 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| height | distance in x of the chief rays from the object points x = -7 and x = 7 in the image plane | position 2 | 14 | mm | 0.1 | printed | text.md, embodiment 7: size of the picture |
| width | distance in y of the chief rays from the object point x = 0 in the image plane, position 1 to position 3 | positions 1 and 3 | 24.9 | mm | 0.52 | printed | text.md, embodiment 7: size of the picture |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Corrected: the radius of surface 11 is printed as 109.37, in Table 4 too. With it the picture is
  blurred along y (RMS 0.16) at every position. With -109.37 it is sharp, and the light meets the
  image plane at a right angle, as the text says.
- The patent gives the angle of the light: "±4.5 degrees about 22 degrees". It is taken as the turn
  of the reflected light, so the mirror turns by ±2.25 degrees. With twice that turn the picture
  would be twice as wide as printed.
- The patent does not say to which side the scanning mirror sends the light. Both sides give the
  same picture.
- Ray trace: the middle of the beam meets the image plane at y = 12.67, 0.00 and -12.67 at the three
  positions. The spots have an RMS radius of at most 2.3 um.
- The patent gives no wavelength. The indices are those at the d line.
- Tables 4 to 6 print the same relay with a projection lens behind it. They are left out: with the
  printed numbers the picture is sharp 640 mm behind the lens and not on the screen at 3720 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
