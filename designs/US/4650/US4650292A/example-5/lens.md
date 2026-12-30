# Camera lens focused by turning a freeform element beside its axis, 4 elements, example 5

- lens: US4650292A/example-5
- source: US4650292A
- example: 5th example, FIG. 9, in text.md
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

- Object at a distance of 16.76 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter 0.1.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1498 | 0.0426 | 1.4917 / 57.4 (acrylic) |  |
| 2 | 0.189 | 0.0856 | air | asphere |
| 3 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) |  |
| 4 | infinity | 0.0122 | air | XY polynomial, turnable element, stop |
| 5 | infinity | 0.012 | 1.4917 / 57.4 (acrylic) | XY polynomial, fixed element |
| 6 | -42.553191 | 0.1073 | air | asphere |
| 7 | 17.415535 | 0.0122 | 1.5905 / 30.9 (polystyrene) | asphere |
| 8 | infinity | 0.6813 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.003E+01 | -6.781E+00 | 1.485E-03 | 1.624E-05 |
| 6 | 0 | -1.434E+00 | -3.274E-02 | -1.099E-04 | -2.97E-07 |
| 7 | 0 | 2.637E+00 | 1.084E+01 | 1.192E-01 | 1.233E-03 |

| term | surface 4 | surface 5 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | 3.1745E-01 | 4.9309E-01 |
| x^1 y^1 | 1.9416E-02 | 2.0374E-02 |
| x^0 y^2 | 3.1725E-01 | 4.9261E-01 |
| x^3 y^0 | 7.3235E-01 | 7.6828E-01 |
| x^2 y^1 | -8.2315E-02 | -9.5244E-02 |
| x^1 y^2 | 2.2562E+00 | 2.3585E+00 |
| x^0 y^3 | -3.7735E-01 | -3.8551E-01 |
| x^4 y^0 | -2.5889E-02 | -2.6488E+01 |
| x^3 y^1 | 8.8754E-01 | 1.3355E+00 |
| x^2 y^2 | -2.7066E+00 | -5.5631E+01 |
| x^1 y^3 | -4.6913E+00 | -6.0622E+00 |
| x^0 y^4 | -3.1827E-01 | -2.678E+01 |
| x^5 y^0 | 1.7938E+01 | 1.51E+01 |
| x^4 y^1 | 6.3013E+00 | 6.307E+00 |
| x^3 y^2 | -2.2539E+02 | -2.53E+02 |
| x^2 y^3 | -1.9065E+00 | -1.9098E+00 |
| x^1 y^4 | 2.6757E+02 | 2.6215E+02 |
| x^0 y^5 | -6.3023E+00 | -6.2411E+00 |
| x^6 y^0 | 3.2409E-03 | 2.1386E-02 |
| x^5 y^1 | -1.8306E-01 | -1.8308E-01 |
| x^4 y^2 | -2.7969E-03 | 5.1649E-02 |
| x^3 y^3 | 1.3301E-01 | 1.3301E-01 |
| x^2 y^4 | 9.2066E-04 | 5.5366E-02 |
| x^1 y^5 | 4.7979E-02 | 4.7988E-02 |
| x^0 y^6 | 2.213E-04 | 1.837E-02 |
| x^8 y^0 |  | 5.7177E-05 |
| x^6 y^2 |  | 2.2871E-04 |
| x^4 y^4 |  | 3.4306E-04 |
| x^2 y^6 |  | 2.2871E-04 |
| x^0 y^8 |  | 5.7177E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| scale_focal_length | magnification times object distance, absolute value |  | 0.9843 |  | 0.035 | printed | constructional data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for a scale focal length of 1. The camera lens has 125 mm. The object distance
  (16.76) is the middle one the lens was made for.
- "Scale focal length" is the word of the patent for the magnification times the object distance.
  The patent says that it may include the distortion of the middle part of the picture; near the
  axis it comes out 1 to 3 percent smaller here.
- The stop is not in the table. The first polynomial face is taken as the stop. No expected value
  depends on it.
- The patent prints no index. The usual d-line values of acrylic, polystyrene are used.
- Check: rays with an opening of f/12 and fields up to 20 degrees meet within 0.0006 (rms) at the
  printed image distance, with all polynomial terms.
- To focus at infinity the turnable element turns about a point beside the axis, 0.6 inch away for
  the lens of 125 mm. In the scale used here this point lies at y = -0.1219. A turn of about 20.3
  degrees focuses to infinity (calculated); the axis point is then as sharp as here.
- The radii of surfaces 6 and 7 are printed as -0.0235 and 0.05742. These numbers are curvatures:
  with them the image distance follows to 0.0005. The radii here are 1 divided by them.
- The term x^0 y^3 of surface 4 is printed as -3.7735. With -0.37735, which fits the same term of
  surface 5 (-0.38551), the picture on the axis is eight times sharper, so it is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
