# Ultra-short-throw projector with a built-in camera, projection path (examples 1 to 3)

- lens: US11835696B2/projection
- source: US11835696B2
- example: Tables 1 and 2 in text.md
- type: projection lens with mirror
- elements: 10
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens of a projector that also watches its own screen: 10 lenses and an aspheric concave
mirror, with a beam splitter at the stop. By Sony Corporation, from the patent "Optical system and
projector".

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
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.1 | 1.4585 / 67.8 | cover glass |
| 2 | sphere | infinity | 8.6 | 1.8052 / 25.46 | prism |
| 3 | sphere | infinity | 3.3 | air |  |
| 4 | sphere | 18.509 | 5.6 | 1.497 / 81.61 | element 1 |
| 5 | sphere | -27.38 | 0.15 | air |  |
| 6 | sphere | 26.669 | 2.5 | 1.8061 / 33.27 | element 2 |
| 7 | sphere | -165.454 | 0.15 | air |  |
| 8 | sphere | 10.966 | 4.2 | 1.4875 / 70.44 | element 3 |
| 9 | sphere | -11.414 | 2.31 | 2.001 / 29.13 | cemented, element 4 |
| 10 | sphere | 10.514 | 5.59 | air |  |
| 11 | sphere | 167.938 | 1.76 | 1.5673 / 42.84 | element 5 |
| 12 | sphere | -9.619 | 0.15 | air |  |
| 13 | sphere | infinity | 17.38 | air | stop |
| 14 | sphere | 30.587 | 3.8 | 1.4875 / 70.44 | element 6 |
| 15 | sphere | -83.024 | 0.15 | air |  |
| 16 | sphere | 16.461 | 5 | 1.5168 / 64.2 | element 7 |
| 17 | sphere | 60.317 | 5.72 | air |  |
| 18 | even asphere | -14.868 | 0.9 | 1.8344 / 37.29 | element 8 |
| 19 | even asphere | 32.658 | 5.92 | air |  |
| 20 | sphere | -24.603 | 6.5 | 1.5688 / 56.04 | element 9 |
| 21 | sphere | -18.109 | 2.97 | air |  |
| 22 | even asphere | -18.228 | 3 | 1.5094 / 56.42 | element 10 |
| 23 | even asphere | -63.301 | 29 | air |  |
| 24 | even asphere | -25.89 | -162.46 | mirror | mirror |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 18 | -0.846 | 0 | 0 | 0 | -1.146E-04 | 0 | 1.545E-06 | 0 | -6.64E-09 | 0 | -1.172E-11 | 0 | 0 | 0 | 0 |
| 19 | -79.933 | 0 | 0 | 0 | -1.2E-04 | 0 | 5.77E-07 | 0 | -1.361E-09 | 0 | 2.133E-12 | -1.464E-13 | 6.359E-16 | 0 | 0 |
| 22 | 0.61 | 0 | 5.599E-02 | -4.689E-03 | -1.727E-04 | 3.853E-06 | 6.815E-07 | 4.738E-08 | 2.226E-09 | 5.628E-11 | -2.775E-12 | -4.552E-14 | -1.41E-16 | 8.703E-20 | 1.269E-21 |
| 23 | -13.621 | 0 | 3.305E-02 | -5.388E-03 | -5.719E-05 | 2.313E-06 | 2.273E-07 | 1.193E-08 | 8.655E-10 | 8.101E-11 | 6.877E-12 | 2.059E-14 | -8.59E-17 | -9.809E-19 | 1.798E-22 |
| 24 | -2.289 | 5.244E-03 | -1.543E-02 | -1.471E-04 | 3.658E-05 | 0 | -1.05E-07 | 0 | 2.281E-10 | 0 | -3.974E-13 | 4.501E-16 | -2.141E-19 | -1.296E-22 | 1.544E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (30 inches from a display of 0.37 inch) | object height 7.4 | 600 | mm | 7 | printed | Tables and text in text.md |
| f_front | focal length of surfaces 1 to 13, size |  | 18.7 | mm | 0.1 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The beam splitter between the stop and surface 14 is a plane that turns the light to one side in
  the projection path and lets it pass in the detection path. The path is drawn straight here, so
  for the projection path the signs behind it are turned round against table 1.
- The picture lies on one side of the axis only.
- Some cells of the tables of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The magnification is 81.0 by real rays, so the spaces belong to a picture of 30 inches from the
  0.37 inch display.
- The table was read by an AI from the text of the patent and traced before it was taken.
