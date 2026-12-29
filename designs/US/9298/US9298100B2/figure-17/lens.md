# Microscope objective with 4 freeform mirrors for ultraviolet light, 40x, NA 0.8

- lens: US9298100B2/figure-17
- source: US9298100B2
- example: FIG. 17, tables 15 and 16
- type: microscope objective, mirrors
- elements: 4
- surfaces: freeform XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.8
- magnification: 0.025
- wavelength_um: 0.193
- reading: AI

## Description

A microscope objective with four freeform mirrors for inspecting wafers with ultraviolet light of
193 nm. It magnifies 40 times with a numerical aperture of 0.8. By Carl Zeiss SMT, from the patent
"Imaging optical system". The mirrors are XY polynomials up to order 8, symmetric in x, and each is
shifted and tilted. The last mirror has a hole for the light, so the middle of the light cone is
blocked. The table goes from the magnified picture to the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j. The
  patent prints X2Y3 for x^2 y^3. The normalization radius ("N radius") is 1 for all mirrors here,
  so x and y stay as they are. For mirrors 3 and 4 the patent prints 0.000000E+00, which cannot be
  meant: one cannot divide by it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.
- Each mirror is shifted in y and then turned about x on its own. The next vertex follows along the
  common axis. The patent prints the turn with the other sign: its "X-rotation" -2.590 of mirror 1
  is a tilt about x of +2.590 here, and so on.

## System

- Object at a distance of 1458.431 from surface 1.
- Numerical aperture at the object 0.02.
- Fields, object height in mm as (x, y): (0, 0.18), (16, 0.18), (0, -15.82), (0, 16.18).
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about -17.33 deg.
- Stop: not given.
- Wavelengths: 0.193 um. The main one is 0.193 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | XY polynomial | 138.358 | 0 | mirror | mirror 1 |
| 3 | coordinate break |  | -462.391 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 352.350 | 0 | mirror | mirror 2 |
| 6 | coordinate break |  | 1011.807 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | 521.060 | 0 | mirror | mirror 3 |
| 9 | coordinate break |  | -429.417 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 523.773 | 0 | mirror | mirror 4 |
| 12 | coordinate break |  | 469.415 |  |  |
| 13 | sphere | infinity |  |  | image, the wafer |

| term | surface 2 | surface 5 | surface 8 | surface 11 |
|---|---|---|---|---|
| K | 2.186021E-01 | -8.967130E-01 | 1.353344E+01 | 1.426428E-01 |
| x^2 y^0 | -2.119566E-03 | -6.122040E-04 | 3.598902E-04 | 2.150055E-05 |
| x^0 y^2 | -1.870353E-03 | -6.339662E-04 | 4.023778E-04 | 2.187467E-05 |
| x^2 y^1 | -2.390768E-05 | 6.494155E-08 | -2.453628E-07 | 3.235225E-09 |
| x^0 y^3 | -2.981028E-05 | 5.780210E-08 | -6.744637E-08 | 4.604016E-09 |
| x^4 y^0 | 1.923306E-08 | 2.795937E-10 | 2.925492E-09 | -1.313710E-12 |
| x^2 y^2 | 4.121148E-07 | 5.095698E-10 | 1.819466E-09 | -5.092789E-12 |
| x^0 y^4 | 4.757534E-07 | 2.387275E-10 | -6.547683E-10 | -2.809211E-12 |
| x^4 y^1 | -1.446899E-09 | 5.301791E-13 | -9.735433E-12 | -3.703196E-15 |
| x^2 y^3 | -7.970490E-09 | 8.235778E-13 | -4.591548E-11 | -1.311139E-14 |
| x^0 y^5 | -6.911626E-09 | 5.427574E-13 | -3.434264E-11 | -8.056144E-15 |
| x^6 y^0 | -6.957804E-12 | 4.031055E-16 | 4.869018E-14 | -2.032419E-18 |
| x^4 y^2 | -6.520224E-12 | 3.388642E-15 | 1.730353E-13 | -5.277652E-18 |
| x^2 y^4 | 5.785767E-11 | 4.106532E-15 | 8.768509E-14 | -5.976002E-18 |
| x^0 y^6 | 5.002226E-11 | -2.665419E-15 | -1.533312E-14 | 3.256782E-19 |
| x^6 y^1 | 3.978450E-14 | -3.458637E-18 | 2.808257E-16 | -2.974086E-21 |
| x^4 y^3 | 1.060921E-15 | -5.135846E-18 | 1.062927E-15 | -1.985462E-20 |
| x^2 y^5 | -2.907745E-13 | 1.367522E-17 | 1.248668E-15 | -1.673351E-20 |
| x^0 y^7 | -1.895272E-13 | 2.948597E-17 | 4.722358E-16 | -2.273773E-22 |
| x^8 y^0 | 0 | 9.742461E-21 | -1.224565E-19 | -5.498909E-24 |
| x^6 y^2 | 0 | -1.149790E-22 | -8.469691E-19 | -3.121995E-23 |
| x^4 y^4 | 0 | -3.605842E-20 | -9.612391E-19 | -9.354588E-23 |
| x^2 y^6 | 0 | -8.956173E-20 | 3.862422E-20 | -1.029099E-22 |
| x^0 y^8 | 0 | -6.962503E-20 | 1.096441E-19 | -3.729022E-23 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | -473.594 | 2.590 | 0 | 0 | decenter first |
| 3 | 0 | 473.594 | -2.590 | 0 | 0 | tilts first |
| 4 | 0 | -625.447 | -13.500 | 0 | 0 | decenter first |
| 6 | 0 | 625.447 | 13.500 | 0 | 0 | tilts first |
| 7 | 0 | -517.418 | 1.408 | 0 | 0 | decenter first |
| 9 | 0 | 517.418 | -1.408 | 0 | 0 | tilts first |
| 10 | 0 | -517.782 | 0.608 | 0 | 0 | decenter first |
| 12 | 0 | 517.782 | -0.608 | 0 | 0 | tilts first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | from the magnified picture to the wafer | 0.025 |  | 0.002 | printed | text, magnifies 40 times |
| na | numerical aperture at the wafer |  | 0.8 |  | 0.004 | printed | text |
| off | object-image shift | distance in y between the middles of the two fields | 522 | mm | 1.57 | printed | text |
| len | distance between object and image | along z | 2048 | mm | 1 | printed | text |
| cra | angle of the middle ray at the image of the microscope | to the normal | 17.1 | deg | 0.4 | printed | text |

## Printed but not compared

- The error of the wavefront, the distortion, the size of the mirrors and the share of the light
  that the hole blocks: see text.md.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the
  magnified picture within 150 um (rms) in the middle of the field, and within 171 um at its edges
  and corners. At the wafer that is 3.8 um and 4.3 um. The magnification comes out as 1/39.996 in x
  and 1/39.996 in y.
- The place of the field is not printed. It was found by tracing: at this place the printed
  object-image shift comes out, and the picture is sharp.
- With the printed sign of the turns there is no picture. With the other sign there is, so the sign
  is certain.
- Up to a numerical aperture of 0.7 at the wafer the rays meet within 8 um in the magnified picture.
  Only the rays at the very edge, above 0.75, miss by more. They probably lie outside the used
  mirrors: the printed sizes and largest angles of the mirrors fit a cone of only about 0.76 in x
  and 0.70 in y, not a round one of 0.8.
