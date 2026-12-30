# Immersion lithography lens for 158 nm, five times smaller, NA 1.1

- lens: US6891596B2/table-7
- source: US6891596B2
- example: Variant of the third embodiment, Tables 7 and 8, in text.md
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

- Object at a distance of 21.98016 from surface 1.
- Stop: surface 44.
- Numerical aperture at the object 0.22.
- Field: image heights up to 11.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.69492203 | air |  |
| 2 | -683.87708296 | 8.000016965 | CaF2 |  |
| 3 | 241.884516194 | 13.492175419 | air |  |
| 4 | -561.327374916 | 8 | CaF2 | asphere |
| 5 | 699.454774317 | 23.282413511 | air |  |
| 6 | 400.792577467 | 11.76229123 | CaF2 | asphere |
| 7 | 293.294615517 | 22.3851886 | air |  |
| 8 | -1055.96231955 | 71.454892862 | CaF2 |  |
| 9 | -483.111728442 | 2.387928569 | air |  |
| 10 | -967.495111648 | 48.847817148 | CaF2 |  |
| 11 | -235.898512938 | 5.659224997 | air |  |
| 12 | -579.940954244 | 54.879651202 | CaF2 |  |
| 13 | -221.837621898 | 1 | air |  |
| 14 | -775.372223325 | 15.08182394 | CaF2 |  |
| 15 | -525.919668017 | 1 | air |  |
| 16 | 660.302511324 | 38.720317303 | CaF2 |  |
| 17 | -732.467949129 | 1 | air | asphere |
| 18 | 147.955956945 | 38.54114012 | CaF2 |  |
| 19 | 174.954421407 | 1 | air |  |
| 20 | 118.333525649 | 33.404122786 | CaF2 |  |
| 21 | 140.216192098 | 28.013496674 | air |  |
| 22 | 788.027919344 | 8.45723969 | CaF2 |  |
| 23 | 83.028332631 | 41.178404325 | air |  |
| 24 | -597.396381251 | 8 | CaF2 |  |
| 25 | 136.956016017 | 31.536496068 | air | asphere |
| 26 | -200.199292002 | 8 | CaF2 |  |
| 27 | 1850.7304978 | 43.4421785 | air |  |
| 28 | -86.362069271 | 8.210360232 | CaF2 |  |
| 29 | -360.17945957 | 7.567422592 | air | asphere |
| 30 | -280.601605332 | 34.872981631 | CaF2 |  |
| 31 | -132.713962995 | 1.004709559 | air |  |
| 32 | -361.662148157 | 37.722697596 | CaF2 |  |
| 33 | -159.16587762 | 1 | air |  |
| 34 | 750.946018427 | 43.541363913 | CaF2 | asphere |
| 35 | -285.806553705 | 25.9300471 | air |  |
| 36 | -169.581349559 | 8.03037784 | CaF2 |  |
| 37 | 1077.11048557 | 5.682989489 | air |  |
| 38 | 1605.65320596 | 43.332820801 | CaF2 |  |
| 39 | -333.794563037 | 1 | air |  |
| 40 | 448.584289713 | 52.027765048 | CaF2 |  |
| 41 | -487.266144069 | 37.3628343 | air | asphere |
| 42 | -256.080121302 | 40.27971493 | CaF2 |  |
| 43 | -353.759022671 | 7.564240001 | air | asphere |
| 44 | infinity | 10.832272687 | air | diaphragm |
| 45 | 1499.14890082 | 42.690870531 | CaF2 |  |
| 46 | -394.545474104 | 2.390581943 | air |  |
| 47 | 188.988736298 | 43.117430646 | CaF2 |  |
| 48 | 731.593986095 | 1 | air | asphere |
| 49 | 114.385997039 | 33.926813476 | CaF2 |  |
| 50 | 184.018639075 | 1 | air |  |
| 51 | 123.35701316 | 93.333990149 | CaF2 |  |
| 52 | infinity | 0.05 | liquid | immersion liquid, to the wafer |

CaF2 is calcium fluoride with the index 1.5584872; liquid is the liquid in front of the wafer with
the index 1.37.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 2.4096 | 2.24623581E-07 | -3.32717029E-11 | 2.75211747E-15 | -3.79240993E-19 | 1.61861324E-23 | 2.15578277E-27 | -2.81811737E-31 |
| 6 | 1.5259 | -1.12174954E-07 | 1.85234618E-11 | -1.7938498E-15 | 2.32576675E-19 | -2.32368876E-23 | 1.17478944E-27 | -2.27644098E-32 |
| 17 | 1.0238 | -4.04184504E-10 | -5.5222123E-14 | 1.07792813E-18 | -9.68577933E-24 | 1.93184487E-27 | -7.97233584E-32 | 1.33745628E-36 |
| 25 | 0.0096 | -6.7367658E-08 | -2.66011173E-12 | -4.29260639E-16 | -8.53658144E-20 | 3.61027613E-23 | -7.30829628E-27 | 1.01538199E-30 |
| 29 | -0.2765 | 3.11326863E-08 | -4.09777758E-12 | -6.25656384E-18 | 1.47181039E-20 | -1.67738576E-24 | 7.46976419E-29 | -2.84782511E-33 |
| 34 | 1.5943 | -3.41875063E-09 | -1.06207572E-14 | -2.75870187E-18 | 1.25443795E-22 | -1.53842992E-26 | 9.81335165E-31 | -2.8855701E-35 |
| 41 | 0.1099 | 3.24105758E-09 | 7.37348572E-14 | -3.58460435E-18 | 2.55537441E-23 | -1.78486202E-28 | 1.62622698E-32 | -1.16103266E-36 |
| 43 | 0.0331 | -4.94661761E-10 | 1.09503739E-13 | -1.45124835E-18 | 6.84809756E-23 | -2.60450711E-27 | 7.57276741E-32 | -7.11474674E-37 |
| 48 | -1.8262 | -4.0008123E-09 | 1.92491101E-13 | 3.74976393E-18 | -4.50566284E-22 | 2.41249474E-26 | -8.61661412E-31 | 1.44171993E-35 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| na_image | numerical aperture at the image | axis | 1.1 |  | 0.011 | printed | text |
| image | paraxial image behind the last surface of the table |  | 0.05 | mm | 0.02 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table does not name it. The text puts the aperture between the fourth and the fifth
  group, where the table has a separate plane.
- The surface numbers are those of the patent, which counts the mask as 0. Surface 1 is a plane in
  front of the first lens.
- Correction: the distance behind surface 21 is printed as 25.013496674. With 28.013496674 the
  reduction, the image and the printed half diameters of all later surfaces are right.
- Correction: for surface 43 the constant C2 is printed as 1.05503739e-13. With 1.09503739e-13 the
  path difference on the axis falls from 50 waves to 0.1.
- No gas is named in this table, so the index is 1.
- The numerical aperture is not printed for this table. The printed half diameters at the last lens
  surface and at the wafer fit 1.1, the value of the first embodiment.
- Aperture: the numerical aperture 1.1 at the image is the one of the patent. The one at the object
  is this times the magnification.
- Field: the printed half diameter at the wafer; the text gives an image size of 22 mm.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
