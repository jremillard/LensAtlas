# Ultra-short-throw projector with a built-in camera, detection path of example 2

- lens: US11835696B2/example-2-detection
- source: US11835696B2
- example: Tables 1, 2, 6 and 7 in text.md
- type: camera lens with mirror
- elements: 7
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- f_number: 1.33
- wavelength_um: 0.5876
- reading: AI

## Description

Camera path of a projector that also watches its own screen: 7 lenses and an aspheric concave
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

- Object at a distance of 0 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.376.
- Field: object heights up to 2.35.
- Image: surface 19, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.45 | 1.5168 / 64.2 | cover glass |
| 2 | sphere | infinity | 1.2 | air |  |
| 3 | even asphere | -3.157 | 1.7 | 1.5094 / 56.42 | element 1 |
| 4 | even asphere | -3.25 | 1.52 | air |  |
| 5 | even asphere | 13.54 | 6 | 1.5163 / 64.07 | element 2 |
| 6 | even asphere | -5.123 | 5.89 | air |  |
| 7 | sphere | infinity | 17.38 | air | stop |
| 8 | sphere | 30.587 | 3.8 | 1.4875 / 70.44 | element 3 |
| 9 | sphere | -83.024 | 0.15 | air |  |
| 10 | sphere | 16.461 | 5 | 1.5168 / 64.2 | element 4 |
| 11 | sphere | 60.317 | 5.72 | air |  |
| 12 | even asphere | -14.868 | 0.9 | 1.8344 / 37.29 | element 5 |
| 13 | even asphere | 32.658 | 5.92 | air |  |
| 14 | sphere | -24.603 | 6.5 | 1.5688 / 56.04 | element 6 |
| 15 | sphere | -18.109 | 2.97 | air |  |
| 16 | even asphere | -18.228 | 3 | 1.5094 / 56.42 | element 7 |
| 17 | even asphere | -63.301 | 29 | air |  |
| 18 | even asphere | -25.89 | -162.46 | mirror | mirror |
| 19 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 2.046E-02 | 0 | -7.252E-03 | 0 | 1.203E-03 | 0 | -5.208E-05 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 6.892E-04 | 0 | -4.37E-04 | 0 | 8.895E-05 | 0 | 4.492E-06 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 6.36E-04 | 0 | -5.084E-05 | 0 | 4.289E-07 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | -0.484 | 0 | 0 | 0 | 2.698E-04 | 0 | 2.503E-06 | 0 | -1.129E-07 | 0 | 1.795E-09 | 0 | 0 | 0 | 0 |
| 12 | -0.846 | 0 | 0 | 0 | -1.146E-04 | 0 | 1.545E-06 | 0 | -6.64E-09 | 0 | -1.172E-11 | 0 | 0 | 0 | 0 |
| 13 | -79.933 | 0 | 0 | 0 | -1.2E-04 | 0 | 5.77E-07 | 0 | -1.361E-09 | 0 | 2.133E-12 | -1.464E-13 | 6.359E-16 | 0 | 0 |
| 16 | 0.61 | 0 | 5.599E-02 | -4.689E-03 | -1.727E-04 | 3.853E-06 | 6.815E-07 | 4.738E-08 | 2.226E-09 | 5.628E-11 | -2.775E-12 | -4.552E-14 | -1.41E-16 | 8.703E-20 | 1.269E-21 |
| 17 | -13.621 | 0 | 3.305E-02 | -5.388E-03 | -5.719E-05 | 2.313E-06 | 2.273E-07 | 1.193E-08 | 8.655E-10 | 8.101E-11 | 6.877E-12 | 2.059E-14 | -8.59E-17 | -9.809E-19 | 1.798E-22 |
| 18 | -2.289 | 5.244E-03 | -1.543E-02 | -1.471E-04 | 3.658E-05 | 0 | -1.05E-07 | 0 | 2.281E-10 | 0 | -3.974E-13 | 4.501E-16 | -2.141E-19 | -1.296E-22 | 1.544E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of surfaces 1 to 7, at 785 nm | indices for 785 nm | 6.48 | mm | 0.1 | printed | Table 5 in text.md |
| m | size of the chip picture against the display (0.317 = 2.6 / 8.2) | picture of 30 inches | 0.317 |  | 0.02 | printed | Text about example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- From surface 8 on the lens is the projection lens of table 1 (the same common part with the
  mirror); the patent leaves it out in the detection table.
- The picture lies on one side of the axis only.
- Some cells of the tables of aspheric terms are empty and the text does not tell which. The places
  were found by real rays: only this order gives a sharp picture without distortion.
- The camera works at 785 nm; the indices are for the d line. The printed focal length of the front
  part follows with indices lower by 1.2 % of n - 1.
- The light is traced from the camera chip to the screen, as in the patent; the camera uses it the
  other way. The table holds for a screen of 30 inches.
- The picture on the screen grows by 8 % more than in proportion from the middle to the edge.
- The table was read by an AI from the text of the patent and traced before it was taken.
