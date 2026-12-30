# Camera lens focused by turning a freeform element beside its axis, 4 elements, example 8

- lens: US4650292A/example-8
- source: US4650292A
- example: 8th example, FIG. 11, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial
- materials: model glass
- configurations: 1
- object: finite
- f_number: 10
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Polaroid that is focused without moving along the axis. Two thin plastic plates have
freeform faces that lie close together and nearly cancel each other. When one plate turns about a
point beside the lens, the pair acts as a weak lens of changing power. This idea was made for
folding instant cameras, where there is no room to move a lens.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- XY polynomial: z = sum of the coefficients times x^i y^j. The surface has no radius of its own;
  its power is in the terms x^2 and y^2.

## System

- Object at a distance of 13.93 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter 0.1.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.145 | 0.0292 | 1.58913 / 61.3 (SK5) |  |
| 2 | 0.2694 | 0.0048 | air |  |
| 3 | 0.267 | 0.0152 | 1.5905 / 30.9 (polystyrene) |  |
| 4 | 0.1503 | 0.0909 | air | asphere |
| 5 | infinity | 0.0122 | 1.4917 / 57.4 (acrylic) |  |
| 6 | infinity | 0.015 | air | XY polynomial, turnable element, stop |
| 7 | infinity | 0.0122 | 1.4917 / 57.4 (acrylic) | XY polynomial, fixed element |
| 8 | 2.897 | 0.8006 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.508E+01 | 1.363E+01 | 1.03E+05 | 1.046E+05 |

| term | surface 6 | surface 7 |
|---|---|---|
| K | 0 | 0 |
| x^1 y^0 | -1.7099E-02 | -1.7225E-02 |
| x^0 y^1 | 2.2753E-03 | 2.2097E-03 |
| x^2 y^0 | 1.6375E-01 | 9.3754E-01 |
| x^1 y^1 | 9.4617E-02 | 9.5766E-02 |
| x^0 y^2 | 1.5192E-01 | 9.2366E-01 |
| x^3 y^0 | 9.9257E-01 | 1.0052E+00 |
| x^2 y^1 | -2.1431E-01 | -2.4252E-01 |
| x^1 y^2 | 1.4404E+00 | 1.4626E+00 |
| x^0 y^3 | -2.6486E-01 | -2.6536E-01 |
| x^4 y^0 | -9.5951E-03 | -1.622E+01 |
| x^3 y^1 | -1.4827E+00 | -1.1177E+00 |
| x^2 y^2 | -1.9776E+00 | -3.7242E+01 |
| x^1 y^3 | -6.8388E+00 | -5.8275E+00 |
| x^0 y^4 | 3.2939E-02 | -1.6024E+01 |
| x^5 y^0 | 3.0359E-01 | -4.8918E+00 |
| x^4 y^1 | 1.6705E+01 | 1.7317E+01 |
| x^3 y^2 | -7.4565E+01 | -8.536E+01 |
| x^2 y^3 | -2.4712E+01 | -2.5217E+01 |
| x^1 y^4 | 6.3656E+01 | 3.7524E+01 |
| x^0 y^5 | 1.6952E+01 | 1.3567E+01 |
| x^6 y^0 | 1.0214E-02 | 1.6309E+03 |
| x^5 y^1 | -2.49E-01 | -2.4904E-01 |
| x^4 y^2 | -1.3165E-02 | 4.8277E+03 |
| x^3 y^3 | 1.423E-01 | 1.4231E-01 |
| x^2 y^4 | 5.1671E-03 | 4.8275E+03 |
| x^1 y^5 | 5.6869E-02 | 5.6893E-02 |
| x^0 y^6 | 1.0566E-03 | 1.6295E+03 |
| x^7 y^0 | 1.2357E-01 | 1.1882E-01 |
| x^6 y^1 | 1.3049E+00 | 1.306E+00 |
| x^5 y^2 | 1.0837E+01 | 1.0856E+01 |
| x^4 y^3 | 1.6926E-01 | 1.6902E-01 |
| x^3 y^4 | -2.7865E+00 | -2.7805E+00 |
| x^2 y^5 | -2.7037E-01 | -2.7089E-01 |
| x^1 y^6 | -2.9553E+00 | -2.9934E+00 |
| x^0 y^7 | -7.3066E-01 | -7.4757E-01 |
| x^8 y^0 | 1.2233E-03 | 4.5586E+02 |
| x^7 y^1 | -3.902E-04 | -3.902E-04 |
| x^6 y^2 | -2.8819E-04 | 1.8234E+03 |
| x^5 y^3 | -7.7884E-05 | -7.7884E-05 |
| x^4 y^4 | 2.0034E-05 | 2.7351E+03 |
| x^3 y^5 | 6.3118E-05 | 6.3118E-05 |
| x^2 y^6 | 6.4329E-05 | 1.8234E+03 |
| x^1 y^7 | 6.2391E-05 | 6.2392E-05 |
| x^0 y^8 | 4.7259E-05 | 4.5585E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| scale_focal_length | magnification times object distance, absolute value |  | 1.0063 |  | 0.035 | printed | constructional data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a scale focal length of 1. The camera lens has 125 mm. The object distance
  (13.93) is the middle one the lens was made for.
- "Scale focal length" is the word of the patent for the magnification times the object distance.
  The patent says that it may include the distortion of the middle part of the picture; near the
  axis it comes out 1 to 3 percent smaller here.
- The stop is not in the table. The first polynomial face is taken as the stop. No expected value
  depends on it.
- The patent prints no index. The usual d-line values of acrylic, polystyrene and the glass SK5 are
  used.
- Check: rays with an opening of f/12 and fields up to 20 degrees meet within 0.0006 (rms) at the
  printed image distance, with all polynomial terms.
- The term x^2 y^0 of surface 7 is printed as 0.93574, in the 7th example, which has the same two
  faces, as 0.93754. The value of the 7th example is used; the difference is too small to see in the
  picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
