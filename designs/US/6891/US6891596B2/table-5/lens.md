# Immersion lithography lens for 158 nm, five times smaller, NA 1.1

- lens: US6891596B2/table-5
- source: US6891596B2
- example: Third embodiment, Tables 5 and 6, FIG. 3, in text.md
- type: lithography, lenses
- elements: 25
- surfaces: sphere, even asphere
- materials: calcium fluoride, the liquid in front of the wafer, one index each
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 1.1
- wavelength_um: 0.1576
- reading: AI

## Description

A five times reducing lens for wafer steppers and scanners, by Carl Zeiss, with a liquid between the
last lens and the wafer. So its aperture can be larger than 1. The beam has two wide places and one
narrow place, and there are no mirrors. It has 25 lenses of calcium fluoride; 9 surfaces are
aspheric. The liquid has an index of 1.37 and is 0.05 mm thick.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index at 157.6 nm, the wavelength of the patent: CaF2 1.5584872 and liquid 1.37.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.96016 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.22.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.621199992 | air |  |
| 2 | -653.380153342 | 10.709637537 | CaF2 |  |
| 3 | 234.866815378 | 14.192447066 | air |  |
| 4 | -541.443785623 | 8.069018137 | CaF2 | asphere |
| 5 | 805.88719281 | 22.060952617 | air |  |
| 6 | 437.017712375 | 16.92540594 | CaF2 | asphere |
| 7 | 315.047933823 | 22.322216303 | air |  |
| 8 | -1055.16610407 | 68.241607282 | CaF2 |  |
| 9 | -440.417777767 | 1.950157109 | air |  |
| 10 | -833.235756565 | 45.202998015 | CaF2 |  |
| 11 | -248.097167968 | 6.967867993 | air |  |
| 12 | -667.629333865 | 58.527118374 | CaF2 |  |
| 13 | -230.265801432 | 1 | air |  |
| 14 | -635.989091493 | 52.889533957 | CaF2 |  |
| 15 | -420.87998053 | 1 | air |  |
| 16 | 682.574050518 | 42.965469096 | CaF2 |  |
| 17 | -650.602325928 | 1 | air | asphere |
| 18 | 143.909393739 | 39.312156678 | CaF2 |  |
| 19 | 170.361039751 | 1 | air |  |
| 20 | 127.368697185 | 33.06470594 | CaF2 |  |
| 21 | 149.75751785 | 27.658696477 | air |  |
| 22 | 893.404652749 | 8 | CaF2 |  |
| 23 | 85.474739309 | 42.082501866 | air |  |
| 24 | -554.412838267 | 8 | CaF2 |  |
| 25 | 133.887772925 | 36.097576773 | air | asphere |
| 26 | -202.032636775 | 8 | CaF2 |  |
| 27 | 1368.82722905 | 39.670298843 | air |  |
| 28 | -87.722719327 | 8.150939605 | CaF2 |  |
| 29 | -341.867554503 | 7.243142706 | air | asphere |
| 30 | -270.393973331 | 34.812062471 | CaF2 |  |
| 31 | -131.925970131 | 1 | air |  |
| 32 | -356.379287278 | 37.218470508 | CaF2 |  |
| 33 | -160.486739217 | 1 | air |  |
| 34 | 728.417353977 | 44.411516365 | CaF2 | asphere |
| 35 | -285.991760803 | 26.777077207 | air |  |
| 36 | -169.413078236 | 8 | CaF2 |  |
| 37 | 1233.43917743 | 5.704973599 | air |  |
| 38 | 1968.95481116 | 42.92503348 | CaF2 |  |
| 39 | -334.243642628 | 1 | air |  |
| 40 | 448.462885926 | 53.515273929 | CaF2 |  |
| 41 | -481.977822359 | 38.864604302 | air | asphere |
| 42 | -257.207339099 | 39.651511432 | CaF2 |  |
| 43 | -352.351244424 | 8.074724759 | air | asphere |
| 44 | infinity | 8.135112666 | air | diaphragm |
| 45 | 1571.53861307 | 41.393617207 | CaF2 |  |
| 46 | -395.530190939 | 4.955628551 | air |  |
| 47 | 189.594554041 | 44.893603417 | CaF2 |  |
| 48 | 737.400220721 | 1.254530428 | air | asphere |
| 49 | 113.971025132 | 34.168140572 | CaF2 |  |
| 50 | 186.560340242 | 1 | air |  |
| 51 | 124.935012572 | 92.227373544 | CaF2 |  |
| 52 | infinity | 0.050000026 | liquid | immersion liquid, to the wafer |

CaF2 is calcium fluoride with the index 1.5584872; liquid is the liquid in front of the wafer with
the index 1.37.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 7.3905 | 2.19490389E-07 | -3.18478613E-11 | 2.65699241E-15 | -3.54396715E-19 | 1.30925174E-23 | 2.26447806E-27 | -2.54478129E-31 |
| 6 | 0.6253 | -1.14294859E-07 | 1.8784238E-11 | -1.79164088E-15 | 2.3430428E-19 | -2.31194499E-23 | 1.12536497E-27 | -2.03074756E-32 |
| 17 | 0.7878 | -3.05430457E-10 | -4.89773138E-14 | 1.0692319E-18 | -1.47516954E-23 | 1.34357246E-27 | -5.2390642E-32 | 8.17069597E-37 |
| 25 | 0.0013 | -6.90183181E-08 | -2.08803493E-12 | -3.48958288E-16 | -3.58451964E-20 | 2.16254654E-23 | -3.98801026E-27 | 6.60002235E-31 |
| 29 | -0.0334 | 3.02609727E-08 | -3.89225347E-12 | -2.10302538E-17 | 1.38850354E-20 | -1.75136031E-24 | 9.45164389E-29 | -4.34831631E-33 |
| 34 | 1.544 | -3.4336733E-09 | -1.34450662E-14 | -2.29266384E-18 | 9.75729876E-23 | -1.35202712E-26 | 8.80518329E-31 | -2.65068179E-35 |
| 41 | 0.0872 | 3.26909809E-09 | 7.760091E-14 | -3.82550397E-18 | 2.2800785E-23 | -2.34153651E-28 | 1.34376006E-32 | -1.01621932E-36 |
| 43 | 0.0312 | -4.99867832E-10 | 1.1531614E-13 | -1.41640795E-18 | 7.05365641E-23 | -2.43649494E-27 | 6.83361566E-32 | -6.2558842E-37 |
| 48 | -1.8716 | -4.01414746E-09 | 1.94301708E-13 | 4.07775064E-18 | -4.70574709E-22 | 2.42642656E-26 | -8.38949812E-31 | 1.38189311E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 1.1 |  | 0.011 | printed | text |
| image | paraxial image behind the last surface of the table |  | 0.050000026 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The text puts the aperture between the fourth and the fifth
  group, where the table has a separate plane.
- The surface numbers are those of the patent, which counts the mask as 0. Surface 1 is a plane in
  front of the first lens.
- Correction: the radii of surfaces 39 and 41 are printed with one digit too few (-334.43642628 and
  -481.77822359). With -334.243642628 and -481.977822359 reduction and image are right to 0.003 mm.
  The distance from the mask is printed as 21.560160; 21.960160, as in the table before, makes the
  path difference smallest.
- The index of calcium fluoride is misread in four rows. The value of all other rows is used.
- The table names the gases but gives them the index 1.
- The numerical aperture is not printed for this table. The printed half diameters at the last lens
  surface and at the wafer fit 1.1, the value of the first embodiment.
- Aperture: the numerical aperture 1.1 at the image is the one of the patent. The one at the object
  is this times the magnification.
- Field: the printed half diameter at the wafer; the text gives an image size of 22 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
