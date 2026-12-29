# Projection optics for extreme ultraviolet lithography, 6 freeform mirrors, 4x, for an arc with a radius of 400 mm at the mask

- lens: US9182578B2/table-1
- source: US9182578B2
- example: tables 1 and 2
- type: lithography, mirrors
- elements: 6
- surfaces: freeform XY polynomial, mirror
- materials: mirrors
- configurations: 1
- object: finite
- magnification: 0.25
- wavelength_um: 0.0135
- reading: AI

## Description

Six freeform mirrors that image a mask onto a wafer, four times smaller, with extreme ultraviolet
light. By Carl Zeiss SMT, from the patent "Imaging optical system and illumination optical system".
The mirrors are XY polynomials up to order 10, symmetric in x. The mirrors have one common axis and
use only the part beside it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Surface: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + the sum of the coefficients times x^i y^j, with
  x and y divided by the normalization radius r_norm first. The patent prints X2Y3 for x^2 y^3.
- The mirrors are not shifted or turned. They are pieces cut from surfaces around one common axis,
  and the light uses only the part beside it.

## System

- Object at a distance of 1715.894 from surface 1.
- Numerical aperture at the object 0.0825. The patent does not print the numerical aperture. 0.33 at
  the wafer, so 0.0825 here, is chosen here for the test, and with it the picture is sharp.
- Fields, object height in mm as (x, y): (0, 264). The field of the patent is an arc with a radius
  of 400 mm at the mask, its place in y is not printed.
- The middle of the light cone at the object is tilted, so that it meets the image at a right angle:
  its slope angle in y is about 10.27 deg.
- Stop: its size is not given.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | -2207.484 | -1158.582 | mirror | mirror 1 |
| 2 | XY polynomial | -90154.738 | 498.932 | mirror | mirror 2 |
| 3 | sphere | infinity | 260.082 | air | plane of the stop |
| 4 | XY polynomial | 566.867 | -603.150 | mirror | mirror 3 |
| 5 | XY polynomial | 948.660 | 1198.155 | mirror | mirror 4 |
| 6 | XY polynomial | 644.470 | -452.234 | mirror | mirror 5 |
| 7 | XY polynomial | 555.685 | 526.540 | mirror | mirror 6 |
| 8 | sphere | infinity |  |  | image, the wafer |

| term | surface 1 | surface 2 | surface 4 | surface 5 | surface 6 | surface 7 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| r_norm | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 | 1.156069E+00 |
| x^2 y^0 | 3.944134E-06 | 1.404973E-05 | -9.781153E-06 | -5.543586E-07 | 1.302744E-06 | -1.190201E-05 |
| x^0 y^2 | -1.828593E-07 | -6.377267E-06 | -1.031184E-06 | 8.325516E-07 | 5.314583E-06 | -1.112356E-05 |
| x^2 y^1 | -4.941921E-09 | 3.109417E-08 | 1.568817E-07 | 2.069423E-09 | -4.861590E-07 | -2.829547E-09 |
| x^0 y^3 | -3.065567E-09 | 3.814488E-08 | 2.272650E-07 | 1.976753E-09 | -4.056309E-07 | 2.675306E-09 |
| x^4 y^0 | -1.431837E-11 | -4.549179E-10 | -2.146317E-09 | 1.074253E-11 | 2.862867E-09 | 4.746677E-12 |
| x^2 y^2 | -7.294784E-12 | -1.096591E-09 | -2.317369E-09 | 3.720133E-12 | 4.844109E-09 | 2.289964E-12 |
| x^0 y^4 | -2.945652E-12 | -1.704039E-10 | -1.549015E-09 | -1.918067E-12 | 2.214187E-09 | 5.218548E-12 |
| x^4 y^1 | 3.415683E-14 | 2.932234E-13 | 2.007659E-11 | 7.497194E-14 | 3.423406E-12 | -5.312960E-14 |
| x^2 y^3 | -1.793988E-14 | 2.906948E-12 | 3.530795E-11 | -2.472491E-14 | 1.854704E-11 | -1.146371E-13 |
| x^0 y^5 | -7.010487E-16 | -1.000023E-12 | 5.307729E-13 | -4.058022E-16 | 1.659331E-11 | -4.860458E-14 |
| x^6 y^0 | -5.026556E-17 | -5.312630E-16 | 3.589473E-15 | -4.073204E-18 | 2.595741E-13 | 1.382552E-16 |
| x^4 y^2 | -1.704047E-16 | -1.016210E-14 | 2.259403E-13 | 2.327452E-16 | 1.011648E-12 | 5.100381E-16 |
| x^2 y^4 | -5.054827E-17 | -1.861679E-14 | 4.807447E-14 | -5.319875E-17 | 3.159346E-13 | 5.649418E-16 |
| x^0 y^6 | -6.233435E-18 | -8.716496E-17 | -4.771466E-14 | 1.056536E-17 | -2.796023E-13 | 1.904290E-16 |
| x^6 y^1 | 3.602039E-19 | 3.348913E-17 | 1.189607E-16 | -2.274352E-19 | -3.965784E-15 | -3.581964E-19 |
| x^4 y^3 | 2.143249E-19 | 1.511365E-16 | 1.622416E-15 | 2.868472E-19 | -1.076836E-14 | -1.168350E-18 |
| x^2 y^5 | 1.161326E-19 | 5.615798E-17 | -1.222372E-15 | 2.816277E-21 | -1.221893E-14 | -9.505895E-19 |
| x^0 y^7 | 7.961066E-22 | 9.381051E-18 | -1.772222E-16 | 2.479222E-21 | -7.536615E-15 | -1.471683E-19 |
| x^8 y^0 | -3.640867E-23 | -1.687235E-20 | -1.296068E-19 | -3.850942E-23 | -8.931996E-18 | 7.547908E-22 |
| x^6 y^2 | -1.023050E-21 | -3.085213E-19 | -2.537843E-18 | -1.169904E-21 | -3.834309E-17 | 3.344785E-21 |
| x^4 y^4 | 3.028641E-22 | -7.040607E-19 | 9.196973E-19 | 2.927225E-22 | 5.855013E-17 | 6.284467E-21 |
| x^2 y^6 | 3.239429E-23 | 1.428498E-19 | -1.821503E-17 | 1.579277E-22 | 2.520268E-16 | 4.700019E-21 |
| x^0 y^8 | -3.537201E-24 | -8.359148E-21 | -2.128984E-18 | 1.698418E-24 | 3.032694E-17 | 9.759308E-22 |
| x^8 y^1 | 7.459119E-26 | 1.537777E-24 | -7.953709E-21 | -3.053095E-25 | 3.267740E-19 | -2.025141E-24 |
| x^6 y^3 | 1.208972E-24 | 9.254187E-22 | -3.568761E-20 | -2.320691E-24 | 1.648190E-18 | -9.813382E-24 |
| x^4 y^5 | -1.045821E-24 | 1.150424E-21 | -4.051226E-20 | 5.044676E-25 | 4.218185E-18 | -1.594355E-23 |
| x^2 y^7 | -3.375889E-25 | -1.194620E-21 | -1.059478E-19 | 1.372226E-25 | 5.280368E-18 | -9.408245E-24 |
| x^0 y^9 | -1.341595E-26 | -5.268920E-23 | -1.679037E-20 | 2.208003E-26 | 6.570853E-19 | -1.375174E-24 |
| x^10 y^0 | 2.448397E-29 | 1.037237E-25 | -8.323044E-24 | -2.454759E-29 | 8.132219E-22 | 6.599322E-27 |
| x^8 y^2 | -3.546031E-29 | 3.090916E-25 | -4.918920E-23 | -2.777086E-28 | 6.956406E-21 | 3.643467E-26 |
| x^6 y^4 | -5.162232E-28 | -8.861590E-25 | -1.281099E-22 | -1.442364E-27 | 1.930921E-20 | 8.637716E-26 |
| x^4 y^6 | 7.259007E-28 | -1.013890E-25 | -1.389358E-22 | 5.124991E-28 | 3.341465E-20 | 9.414062E-26 |
| x^2 y^8 | 2.521126E-28 | 1.956583E-24 | -2.277347E-22 | -5.363091E-29 | 2.794363E-20 | 4.259016E-26 |
| x^0 y^10 | 1.643000E-29 | 1.128324E-25 | -4.131545E-23 | -4.165055E-30 | 2.583987E-21 | 6.903764E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 0.25 |  | 0.002 | printed | text, 4x smaller at the wafer |

## Printed but not compared

- The size of the spots over the field: the patent does not give it for this design. The wavefront
  and the distortion of the last design.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of a cone with NA 0.33 meet at the
  mask within 0.48 um (rms) in the middle of the field. At the wafer that is 0.12 um. The
  magnification comes out as 1/4.000 in x and 1/3.999 in y.
- The place of the field was found by tracing. The picture is sharp there, and gets worse quickly on
  both sides of it.
