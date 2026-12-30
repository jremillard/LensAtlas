# Short-throw projection lens with a mirror, f/4, example 1

- lens: US11181724B2/example-1
- source: US11181724B2
- example: Tables 1 and 2 in text.md
- type: projection lens with mirror
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for a 0.37 inch display with 11 lenses and an aspheric concave mirror. By Sony
Corporation, from the patent "Projection optical system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.5 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.125.
- Field: object heights up to 7.4.
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.1 | 1.4584 / 67.82 | cover glass |
| 2 | sphere | infinity | 8.6 | 1.8052 / 25.46 | prism |
| 3 | sphere | infinity | 3.3 | air |  |
| 4 | sphere | 27.39 | 3.6 | 1.5182 / 58.96 | element 1 |
| 5 | sphere | -45.63 | 0.8 | air |  |
| 6 | even asphere | 9.85 | 3.5 | 1.4971 / 81.56 | element 2 |
| 7 | even asphere | 33.24 | 2.79 | air |  |
| 8 | sphere | 12.83 | 5.1 | 1.497 / 81.61 | element 3 |
| 9 | sphere | -7.55 | 0.7 | 1.9108 / 35.25 | cemented, element 4 |
| 10 | sphere | 10.74 | 3.59 | air |  |
| 11 | sphere | -1086.63 | 1.85 | 1.5814 / 40.89 | element 5 |
| 12 | sphere | -7.81 | 0 | air |  |
| 13 | sphere | infinity | 7.85 | air | stop |
| 14 | sphere | 46.02 | 3.2 | 1.4875 / 70.44 | element 6 |
| 15 | sphere | -18.69 | 2.49 | air |  |
| 16 | sphere | 14.5 | 3.09 | 1.4875 / 70.44 | element 7 |
| 17 | sphere | 101.31 | 2.8 | air |  |
| 18 | even asphere | -10.39 | 0.7 | 1.882 / 37.22 | element 8 |
| 19 | even asphere | 77.52 | 5.39 | air |  |
| 20 | sphere | -14.84 | 3.3 | 1.5174 / 52.15 | element 9 |
| 21 | sphere | -13.01 | 0.15 | air |  |
| 22 | sphere | -20.75 | 3.3 | 1.9108 / 35.25 | element 10 |
| 23 | sphere | -17.13 | 0.7 | air |  |
| 24 | even asphere | -17.3 | 3 | 1.5094 / 56.42 | element 11 |
| 25 | even asphere | -19.18 | 56.4 | air |  |
| 26 | even asphere | -24.89 | -157.07 | mirror | mirror |
| 27 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 0.024 | 0 | 0 | 6.052E-05 | 0 | -1.031E-06 | 0 | 8.765E-09 | 0 | -1.52E-10 | 1.799E-12 | 1.079E-13 | 1.251E-15 | -1.167E-17 | 0 |
| 7 | 8.355 | 0 | 0 | 2.179E-04 | 0 | -2.21E-06 | 0 | -1.361E-08 | 0 | 6.669E-10 | 2.834E-11 | -3.6E-13 | 0 | 0 | 0 |
| 18 | -3.966 | 0 | 0 | -2.504E-04 | 0 | 1.589E-06 | 0 | 3.09E-09 | 0 | -1.27E-10 | 0 | 0 | 0 | 0 | 0 |
| 19 | -9.1405 | 0 | 0 | -1.228E-04 | 0 | 6.756E-07 | 0 | 1.381E-09 | 0 | -4.54E-11 | 0 | 0 | 0 | 0 | 0 |
| 24 | 0.166 | 1.129E-02 | 3.908E-04 | 2.023E-05 | 8.883E-06 | 6.092E-07 | -1.55E-09 | -5.858E-09 | 5.739E-12 | -4.161E-11 | 2.137E-13 | 3.551E-15 | -2.105E-17 | 8.497E-21 | -1.392E-22 |
| 25 | 1.227 | 1.336E-02 | 9.06E-04 | -4.599E-05 | 1.235E-05 | 7.964E-07 | -2.372E-09 | -4.882E-09 | -3.031E-11 | -2.766E-11 | 1.759E-13 | 1.847E-15 | -7.701E-18 | 3.34E-21 | -1.428E-22 |
| 26 | -5.537 | -1.291E-02 | 1.042E-04 | -6.171E-06 | 0 | 6.415E-09 | 0 | -8.684E-12 | 0 | 6.421E-15 | -2.562E-18 | 3.296E-22 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (size, without its sign) | picture of 30 inches | 1.83 | mm | 0.012 | printed | Table 3 in text.md |
| y | height of the picture on the screen (30 inches from a display of 0.37 inch) | object height 7.4 | 600 | mm | 7 | printed | Tables and text in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the display to the screen, as in the patent. A real picture lies between the
  lenses and the mirror.
- The patent gives the focal length for several picture sizes (21 to 200 inches). The spaces of the
  table follow the value for 30 inches: the magnification is 81.0 by real rays, and a 30 inch
  picture of the 0.37 inch display needs 81.1. The spaces for other sizes are not printed; surfaces
  14 to 19 move for them.
- The picture lies on one side of the axis only: display points from about 1.4 to 7.4 mm from the
  axis are used.
- At the outermost display point (7.4 mm) the rays at one edge of the light cone miss the picture;
  they pass the edge of the first aspheric element, where a rim must stop them.
- Planes without a function in the table are left out and their spaces added. The table does not
  name the stop; it lies between the first and second group, at the plane where the light of
  parallel middle rays crosses the axis.
- Some cells of the table of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The table was read by an AI from the text of the patent and traced before it was taken.
