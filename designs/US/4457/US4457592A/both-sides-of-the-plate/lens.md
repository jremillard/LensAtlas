# Camera lens focused by sliding a plate sideways, 5 elements, 113.86 mm, f/3.8

- lens: US4457592A/both-sides-of-the-plate
- source: US4457592A
- example: (26) and (27) in text.md, other terms for the TABLE
- type: camera lens
- elements: 5
- surfaces: sphere, freeform XY polynomial, decentered
- materials: model glass
- configurations: 3
- object: infinity, 2320, 840
- focal_length_mm: 113.86
- f_number: 3.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by James G. Baker for Polaroid Corporation, from the patent "Optical system utilizing a
transversely movable plate for focusing". Nothing moves along the axis. The third element is a thin
plate with cubic surfaces on both sides, weaker than in the preferred embodiment. The fixed fourth
element has a cubic surface that cancels both. If the plate slides sideways, the three surfaces together
act like a weak lens whose power grows with the shift, and that focuses the lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Index and Abbe number are at the d line (587.6 nm).
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of C x^m y^n, with r² = x² + y².
- The patent calls the optical axis X, the direction of the shift Y and the third axis Z. Here they are z,
  y and x.
- A coordinate break shifts the axes for everything after it.

## System

- Object: see the table. The distances count from surface 1.
- Stop: 1.36632 behind surface 4, the middle of the space. The text puts the iris and the shutter in the
  central air space, in front of the sliding plate.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image: surface 13, plane.

| position | object distance | y5 |
|---|---|---|
| 1 | infinity | -9.18 |
| 2 | 2320 | 0 |
| 3 | 840 | 16.1 |

y5 is the shift of the plate in mm.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 41.7069 | 7.4009 | 1.678 / 55.2 | element A |
| 2 | sphere | 3503.4722 | 5.94349 | air |  |
| 3 | sphere | -79.2807 | 2.2772 | 1.596 / 39.2 | element B |
| 4 | sphere | 59.8562 | 2.73264 | air |  |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 2.04948 | 1.592 / 30.8 | sliding plate C, surface 5 in the patent |
| 7 | XY polynomial | infinity | 0 | air | sliding plate C, surface 6 in the patent |
| 8 | coordinate break |  | 0.22772 |  |  |
| 9 | XY polynomial | infinity | 2.04948 | 1.592 / 30.8 | element D, surface 7 in the patent |
| 10 | sphere | 50.5425 | 4.05342 | air | surface 8 in the patent |
| 11 | sphere | 89.0499 | 6.8316 | 1.67 / 47.1 | element E, surface 9 in the patent |
| 12 | sphere | -55.2904 | 102.115 | air | surface 10 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 7 | surface 9 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^1 | -2.753759E-05 | 2.753759E-05 | 5.507517E-05 |
| x^4 y^1 | 1.106101E-09 | -1.106101E-09 | -2.212796E-09 |
| x^0 y^3 | -9.418317E-06 | 9.418317E-06 | 1.884435E-05 |
| x^2 y^3 | 9.519963E-12 | -9.519963E-12 | -1.903993E-11 |
| x^0 y^5 | 5.128880E-10 | -5.128880E-10 | -1.025181E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | y5 | 0 | 0 | 0 | decenter first |
| 8 | 0 | -y5 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | position 2 | 113.86 | mm | 0.2 | printed | (10) in text.md |

## Printed but not compared

- Total shift of the plate, 34.26 mm from infinity to 0.6 m: ray tracing gives 35.9 mm. See the notes.

## Notes

- The patent prints all numbers divided by 113.86 mm. They are multiplied here.
- The radii, spaces and glasses are those of the preferred embodiment, as the text says. Only the cubic
  terms of surfaces 5, 6 and 7 of the patent (6, 7 and 9 here) are other ones.
- The film distance and the shifts of the plate are not printed. The film distance is the sharpest one
  for 2.32 m without a shift, and the shifts give the sharpest image on the axis at that film
  distance. For 0.6 m the shift is 26.76 mm, so the way from infinity is 35.9 mm; the text says 34.26,
  roughly twice the way of the preferred embodiment.
- That object distances count from surface 1 is an assumption.
- The terms were read by an AI from the text of the patent and traced with real rays before they were
  taken.
